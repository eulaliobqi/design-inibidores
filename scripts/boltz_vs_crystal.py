#!/usr/bin/env python3
"""Boltz-2 contra complexos cristalograficos tripsina-inibidor (resposta ao Revisor 2, ponto 2.3).

Subcomandos
  make     le os cristais em data-boltz-vs-crystal/refs, escolhe o par receptor-ligante com mais contatos,
           escreve os YAML do Boltz-2 (A = tripsina, B = inibidor, sequencias de SEQRES) e o manifest.json
  analyze  compara cada predicao do Boltz-2 com o cristal e escreve results.csv / results.json
  selftest valida as metricas sem Boltz (identidade, renumeracao, movimento rigido global, deslocamento
           conhecido do ligante, comparacao com um calculo independente)

Metricas (convencoes CAPRI; DockQ calculado como em Basu & Wallner 2016, com implementacao propria)
  rec_rmsd   RMSD de CA do receptor apos superposicao nos atomos do esqueleto do receptor
  lrms       RMSD do esqueleto do ligante apos essa superposicao (sem reajuste)
  irms       RMSD do esqueleto dos residuos de interface (<= 10 A no cristal), superposicao nesses residuos
  fnat       fracao dos contatos residuo-residuo do cristal (atomos pesados <= 5 A) recuperados
  dockq      (fnat + 1/(1+(irms/1.5)^2) + 1/(1+(lrms/8.5)^2)) / 3
  p1_*       residuo P1 (carbonila C mais proxima do OG da Ser195 no cristal): mesmo residuo no S1 da predicao?
O alinhamento cristal-predicao e por sequencia (residuos sem coordenada no cristal sao ignorados),
entao a numeracao do Boltz (1..N) nao importa.
"""
import argparse, csv, glob, json, math, os, sys
from pathlib import Path

import numpy as np
from Bio.PDB import PDBParser, MMCIFParser
from Bio.Align import PairwiseAligner
from Bio.SeqUtils import seq1

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data-boltz-vs-crystal"
BB = ("N", "CA", "C", "O")

# nome, pdb, cadeias candidatas do receptor, do ligante, papel, data de liberacao no PDB
REFS = [
    ("2PTC_BPTI", "2PTC", "E", "I", "BPTI x tripsina bovina (molde dos subsitios)", "1980s"),
    ("1SFI_SFTI1", "1SFI", "A", "I", "SFTI-1 x tripsina bovina (molde dos subsitios)", "1999"),
    ("1AVW_SKTI", "1AVW", "A", "B", "SKTI x tripsina suina", "1997"),
    ("1TAB_BBI", "1TAB", "E", "I", "BBI (Phaseolus, dominio de ligacao a tripsina) x tripsina bovina", "1990s"),
    ("8UO7_MVN", "8UO7", "A", "C", "microviridina J desacetilada (peptideo ciclico de 12 aa) x tripsina bovina", "2024"),
    ("8WK1_DZ21K", "8WK1", "AC", "BD", "proteina semelhante a Kunitz de Durio x tripsina bovina", "2024"),
    ("9CT1_M271", "9CT1", "AC", "BD", "Kunitz-STI M271 x tripsina suina", "2025"),
]
PEPTIDE_MAX = 20  # ligantes de ate 20 residuos: msa vazio (como nos candidatos)


# ------------------------------------------------------------------ utilidades de estrutura
def load(path):
    p = Path(path)
    parser = MMCIFParser(QUIET=True) if p.suffix.lower() in (".cif", ".mmcif") else PDBParser(QUIET=True)
    return parser.get_structure(p.stem, str(p))[0]


def std_residues(chain):
    out = []
    for r in chain:
        if r.id[0] != " " or "CA" not in r:
            continue
        out.append(r)
    return out


def rseq(res):
    return "".join(seq1(r.get_resname(), custom_map={"MSE": "M"}) or "X" for r in res)


def align_map(res_a, res_b):
    """pares (indice em a, indice em b) alinhados por sequencia."""
    al = PairwiseAligner()
    al.mode = "global"
    al.match_score, al.mismatch_score = 2, -1
    al.open_gap_score, al.extend_gap_score = -3, -0.5
    best = al.align(rseq(res_a), rseq(res_b))[0]
    pairs = []
    for (a0, a1), (b0, b1) in zip(*best.aligned):
        pairs.extend(zip(range(a0, a1), range(b0, b1)))
    return pairs


def bb_coords(ra, rb):
    """coordenadas do esqueleto presentes nos dois residuos"""
    xa, xb = [], []
    for n in BB:
        if n in ra and n in rb:
            xa.append(ra[n].coord)
            xb.append(rb[n].coord)
    return xa, xb


def kabsch(P, Q):
    """R,t que levam P sobre Q (minimiza RMSD): Q ~ P @ R.T + t"""
    P, Q = np.asarray(P, float), np.asarray(Q, float)
    pc, qc = P.mean(0), Q.mean(0)
    H = (P - pc).T @ (Q - qc)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1, 1, d])
    R = Vt.T @ D @ U.T
    return R, qc - pc @ R.T


def rmsd(P, Q):
    P, Q = np.asarray(P, float), np.asarray(Q, float)
    return float(np.sqrt(((P - Q) ** 2).sum(1).mean()))


def heavy(res):
    return [a for a in res if a.element != "H"]


def res_contacts(ra, rb, cutoff):
    """pares (i,j) de residuos com algum par de atomos pesados <= cutoff"""
    ca = [(i, np.array([a.coord for a in heavy(r)])) for i, r in enumerate(ra)]
    cb = [(j, np.array([a.coord for a in heavy(r)])) for j, r in enumerate(rb)]
    out = set()
    for i, A in ca:
        for j, B in cb:
            if np.min(np.linalg.norm(A[:, None] - B[None], axis=2)) <= cutoff:
                out.add((i, j))
    return out


def pick_pair(model, rec_ids, lig_ids):
    """entre as cadeias candidatas, o par receptor-ligante com mais contatos <= 5 A"""
    best, bestn = None, -1
    for rc in rec_ids:
        for lc in lig_ids:
            if rc not in [c.id for c in model] or lc not in [c.id for c in model]:
                continue
            n = len(res_contacts(std_residues(model[rc]), std_residues(model[lc]), 5.0))
            if n > bestn:
                best, bestn = (rc, lc), n
    return best, bestn


def seqres(pdb_path):
    seqs = {}
    for line in open(pdb_path):
        if line.startswith("SEQRES"):
            ch = line[11]
            seqs.setdefault(ch, []).extend(line[19:].split())
    return {c: "".join(seq1(x, custom_map={"MSE": "M"}) or "X" for x in v) for c, v in seqs.items()}


# ------------------------------------------------------------------ make
def cmd_make(a):
    refs = DATA / "refs"
    yd = DATA / "boltz_yaml"
    yd.mkdir(exist_ok=True)
    manifest = {}
    for name, pdb, rc, lc, role, rel in REFS:
        f = refs / f"{pdb}.pdb"
        if not f.exists():
            print("sem cristal:", f)
            continue
        model = load(f)
        (rch, lch), n = pick_pair(model, rc, lc)
        ss = seqres(f)
        rs, ls = ss[rch], ss[lch]
        msa_l = "      msa: empty\n" if len(ls) <= PEPTIDE_MAX else ""
        (yd / f"{name}.yaml").write_text(
            "version: 1\nsequences:\n  - protein:\n      id: A\n"
            f"      sequence: {rs}\n  - protein:\n      id: B\n      sequence: {ls}\n{msa_l}")
        manifest[name] = {"pdb": pdb, "receptor_chain": rch, "ligand_chain": lch, "role": role,
                          "release": rel, "n_contacts_5A": n, "receptor_len": len(rs), "ligand_len": len(ls),
                          "ligand_modeled": len(std_residues(model[lch]))}
        print(f"{name}: {pdb} {rch}-{lch}  contatos={n}  rec={len(rs)}  lig={len(ls)} ({manifest[name]['ligand_modeled']} com coordenada)")
    (DATA / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print("YAML em", yd)


# ------------------------------------------------------------------ metricas
def compare(cry, pred, rch, lch, pr="A", pl="B"):
    """cry/pred: modelos Bio.PDB. Devolve dict de metricas."""
    cR, cL = std_residues(cry[rch]), std_residues(cry[lch])
    pR, pL = std_residues(pred[pr]), std_residues(pred[pl])
    mR, mL = align_map(cR, pR), align_map(cL, pL)
    if not mR or not mL:
        raise ValueError("alinhamento vazio")

    # superposicao no esqueleto do receptor
    Xc, Xp = [], []
    for i, j in mR:
        a, b = bb_coords(cR[i], pR[j])
        Xc += a
        Xp += b
    R, t = kabsch(Xp, Xc)
    move = lambda x: np.asarray(x) @ R.T + t
    out = {}
    out["rec_rmsd_bb"] = rmsd(move(Xp), Xc)
    ca_c = [cR[i]["CA"].coord for i, j in mR]
    ca_p = [pR[j]["CA"].coord for i, j in mR]
    out["rec_rmsd_ca"] = rmsd(move(ca_p), ca_c)

    # ligante (sem reajuste)
    Lc, Lp = [], []
    for i, j in mL:
        a, b = bb_coords(cL[i], pL[j])
        Lc += a
        Lp += b
    out["lrms"] = rmsd(move(Lp), Lc)
    # dobramento do ligante isolado (CA)
    ca_lc = [cL[i]["CA"].coord for i, j in mL]
    ca_lp = [pL[j]["CA"].coord for i, j in mL]
    R2, t2 = kabsch(ca_lp, ca_lc)
    out["lig_fold_rmsd_ca"] = rmsd(np.asarray(ca_lp) @ R2.T + t2, ca_lc)
    out["lig_aligned_res"] = len(mL)

    # interface do cristal (10 A, esqueleto) e contatos (5 A)
    c10 = res_contacts(cR, cL, 10.0)
    c5 = res_contacts(cR, cL, 5.0)
    idxR = {i: j for i, j in mR}
    idxL = {i: j for i, j in mL}
    ifR = sorted({i for i, j in c10 if i in idxR})
    ifL = sorted({j for i, j in c10 if j in idxL})
    Xi_c, Xi_p = [], []
    for i in ifR:
        a, b = bb_coords(cR[i], pR[idxR[i]])
        Xi_c += a
        Xi_p += b
    for j in ifL:
        a, b = bb_coords(cL[j], pL[idxL[j]])
        Xi_c += a
        Xi_p += b
    Ri, ti = kabsch(Xi_p, Xi_c)
    out["irms"] = rmsd(np.asarray(Xi_p) @ Ri.T + ti, Xi_c)
    out["n_interface_res"] = len(ifR) + len(ifL)

    nat = [(i, j) for i, j in c5 if i in idxR and j in idxL]
    pc5 = res_contacts(pR, pL, 5.0)
    hit = sum((idxR[i], idxL[j]) in pc5 for i, j in nat)
    out["fnat"] = hit / len(nat) if nat else float("nan")
    out["n_native_contacts"] = len(nat)
    out["dockq"] = (out["fnat"] + 1 / (1 + (out["irms"] / 1.5) ** 2) + 1 / (1 + (out["lrms"] / 8.5) ** 2)) / 3
    f, l, i_ = out["fnat"], out["lrms"], out["irms"]
    out["capri"] = ("high" if f >= 0.5 and (l <= 1 or i_ <= 1) else
                    "medium" if f >= 0.3 and (l <= 5 or i_ <= 2) else
                    "acceptable" if f >= 0.1 and (l <= 10 or i_ <= 4) else "incorrect")
    out.update(catalytic(cR, cL, pR, pL, idxR, idxL, move))
    return out


def find(res, resseq, name=None):
    for r in res:
        if r.id[1] == resseq and r.id[2] == " " and (name is None or r.get_resname() == name):
            return r
    return None


def catalytic(cR, cL, pR, pL, idxR, idxL, move):
    """P1 e geometria do sitio ativo (numeracao quimotripsinogenio: Asp189, Ser195)."""
    out = {}
    ser = find(cR, 195, "SER")
    asp = find(cR, 189, "ASP")
    if ser is None or asp is None or "OG" not in ser:
        out["p1_note"] = "Ser195/Asp189 nao encontrados na numeracao do cristal"
        return out
    ci = {r.id: i for i, r in enumerate(cR)}
    ser_i, asp_i = ci[ser.id], ci[asp.id]
    ser_p = pR[idxR[ser_i]] if ser_i in idxR else None
    asp_p = pR[idxR[asp_i]] if asp_i in idxR else None

    def nearest_c(lig, og):
        best, bd = None, 1e9
        for k, r in enumerate(lig):
            if "C" in r:
                d = np.linalg.norm(r["C"].coord - og)
                if d < bd:
                    best, bd = k, d
        return best, bd

    k, d = nearest_c(cL, ser["OG"].coord)
    out["p1_residue_crystal"] = f"{cL[k].get_resname()}{cL[k].id[1]}"
    out["scissile_C_OG_crystal"] = float(d)
    if ser_p is None or "OG" not in ser_p:
        return out
    og_p = move(ser_p["OG"].coord[None])[0]
    kp, dp = None, 1e9
    for q, r in enumerate(pL):
        if "C" in r:
            dd = np.linalg.norm(move(r["C"].coord[None])[0] - og_p)
            if dd < dp:
                kp, dp = q, dd
    out["scissile_C_OG_pred"] = float(dp)
    inv = {j: i for i, j in idxL.items()}
    out["p1_residue_pred"] = f"{pL[kp].get_resname()}{pL[kp].id[1]}"
    out["p1_same_residue"] = bool(inv.get(kp) == k)
    # desvio do CA do P1 e da ponta da cadeia lateral (apos superposicao no receptor)
    if k in idxL:
        rp = pL[idxL[k]]
        out["p1_ca_dev"] = float(np.linalg.norm(move(rp["CA"].coord[None])[0] - cL[k]["CA"].coord))
        sc = [a for a in cL[k] if a.get_id() not in BB and a.element != "H"]
        tip_c = max(sc, key=lambda a: np.linalg.norm(a.coord - cL[k]["CA"].coord)) if sc else cL[k]["CA"]
        if tip_c.get_id() in rp:
            out["p1_tip_dev"] = float(np.linalg.norm(move(rp[tip_c.get_id()].coord[None])[0] - tip_c.coord))
        ods = [asp[x].coord for x in ("OD1", "OD2") if x in asp]
        out["p1_tip_Asp189_crystal"] = float(min(np.linalg.norm(tip_c.coord - o) for o in ods))
        if asp_p is not None and tip_c.get_id() in rp:
            ods_p = [move(asp_p[x].coord[None])[0] for x in ("OD1", "OD2") if x in asp_p]
            out["p1_tip_Asp189_pred"] = float(min(np.linalg.norm(move(rp[tip_c.get_id()].coord[None])[0] - o) for o in ods_p))
    return out


# ------------------------------------------------------------------ analyze
def read_conf(pdb_path):
    stem = Path(pdb_path).stem  # name_model_0
    for f in Path(pdb_path).parent.glob(f"confidence_{stem}.json"):
        d = json.loads(f.read_text())
        return {k: d.get(k) for k in ("confidence_score", "iptm", "ptm", "complex_plddt")}
    return {}


def cmd_analyze(a):
    man = json.loads((DATA / "manifest.json").read_text())
    rows = []
    for name, m in man.items():
        cry = load(DATA / "refs" / f"{m['pdb']}.pdb")
        files = sorted(glob.glob(str(Path(a.pred_dir) / "**" / f"{name}_model_*.pdb"), recursive=True)
                       + glob.glob(str(Path(a.pred_dir) / "**" / f"{name}_model_*.cif"), recursive=True))
        if not files:
            print("sem predicao para", name)
        for f in files:
            try:
                r = compare(cry, load(f), m["receptor_chain"], m["ligand_chain"])
            except Exception as e:
                print("erro", f, e)
                continue
            r.update({"ref": name, "pdb": m["pdb"], "role": m["role"], "release": m["release"],
                      "prediction": os.path.relpath(f, a.pred_dir), "ligand_len": m["ligand_len"]})
            r.update(read_conf(f))
            rows.append(r)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.json").write_text(json.dumps(rows, indent=1))
    keys = sorted({k for r in rows for k in r}, key=lambda k: (k not in ("ref", "pdb", "prediction"), k))
    with open(out / "results.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    summarize(rows)


def summarize(rows):
    print(f"\n{'ref':14s} {'n':>2s} {'conf>':>6s} {'DockQ(top)':>10s} {'CAPRI(top)':>10s} {'L-rms':>6s} {'i-rms':>6s} {'fnat':>5s} {'P1 ok':>5s}  melhor DockQ")
    for ref in dict.fromkeys(r["ref"] for r in rows):
        rr = [r for r in rows if r["ref"] == ref]
        top = max(rr, key=lambda r: r.get("confidence_score") or -1)
        best = max(rr, key=lambda r: r["dockq"])
        print(f"{ref:14s} {len(rr):2d} {top.get('confidence_score') or float('nan'):6.3f} {top['dockq']:10.3f} "
              f"{top['capri']:>10s} {top['lrms']:6.2f} {top['irms']:6.2f} {top['fnat']:5.2f} "
              f"{str(top.get('p1_same_residue')):>5s}  {best['dockq']:.3f}")


# ------------------------------------------------------------------ selftest
def _write_renamed(model, mapping, path, transform=None):
    """grava o complexo com cadeias renomeadas, residuos renumerados de 1..N e transformacao opcional (R,t) por cadeia"""
    lines, serial = [], 1
    for old, new in mapping.items():
        for n, r in enumerate(std_residues(model[old]), start=1):
            for at in r:
                x = at.coord
                if transform and old in transform:
                    Rm, tv = transform[old]
                    x = x @ Rm.T + tv
                lines.append(f"ATOM  {serial:5d} {at.get_name():<4s} {r.get_resname():>3s} {new}{n:4d}    "
                             f"{x[0]:8.3f}{x[1]:8.3f}{x[2]:8.3f}  1.00  0.00          {at.element:>2s}")
                serial += 1
    Path(path).write_text("\n".join(lines) + "\nEND\n")


def _rot(axis, deg):
    axis = np.asarray(axis, float) / np.linalg.norm(axis)
    th = math.radians(deg)
    K = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + math.sin(th) * K + (1 - math.cos(th)) * K @ K


def cmd_selftest(a):
    import tempfile
    ok = True

    def check(cond, msg):
        nonlocal ok
        print(("OK   " if cond else "FALHA"), msg)
        ok &= bool(cond)

    tmp = Path(tempfile.mkdtemp())
    for pdb, rch, lch in (("2PTC", "E", "I"), ("1SFI", "A", "I"), ("1AVW", "A", "B")):
        cry = load(DATA / "refs" / f"{pdb}.pdb")
        # 1) identidade com cadeias e numeracao diferentes
        p = tmp / f"{pdb}_id.pdb"
        _write_renamed(cry, {rch: "A", lch: "B"}, p)
        r = compare(cry, load(p), rch, lch)
        check(r["lrms"] < 1e-2 and r["irms"] < 1e-2 and abs(r["fnat"] - 1) < 1e-9 and r["dockq"] > 0.999 and r["p1_same_residue"],
              f"{pdb} identidade: lrms={r['lrms']:.4f} irms={r['irms']:.4f} fnat={r['fnat']:.2f} dockq={r['dockq']:.3f} P1={r['p1_residue_crystal']}")
        # 2) movimento rigido do complexo todo nao muda nada
        Rg, tg = _rot([1, 2, 3], 73), np.array([10.0, -5.0, 22.0])
        p = tmp / f"{pdb}_rigid.pdb"
        _write_renamed(cry, {rch: "A", lch: "B"}, p, {rch: (Rg, tg), lch: (Rg, tg)})
        r2 = compare(cry, load(p), rch, lch)
        check(abs(r2["lrms"]) < 1e-2 and abs(r2["dockq"] - r["dockq"]) < 1e-3, f"{pdb} movimento rigido global: lrms={r2['lrms']:.4f}")
        # 3) ligante deslocado em 5 A sem rotacao: L-rms = 5 A (calculo independente)
        shift = np.array([5.0, 0, 0])
        p = tmp / f"{pdb}_shift.pdb"
        _write_renamed(cry, {rch: "A", lch: "B"}, p, {lch: (np.eye(3), shift)})
        r3 = compare(cry, load(p), rch, lch)
        check(abs(r3["lrms"] - 5.0) < 1e-2 and r3["dockq"] < r["dockq"] - 0.2,
              f"{pdb} ligante a 5 A: lrms={r3['lrms']:.3f} (esperado 5.000) fnat={r3['fnat']:.2f} dockq={r3['dockq']:.3f} {r3['capri']}")
        # 4) ligante girado 40 graus em torno do proprio centroide: compara com RMSD calculado direto
        L = std_residues(cry[lch])
        cen = np.mean([at.coord for r_ in L for at in r_ if at.get_name() in BB], axis=0)
        Rl = _rot([0, 1, 1], 40)
        tl = cen - cen @ Rl.T
        p = tmp / f"{pdb}_rot.pdb"
        _write_renamed(cry, {rch: "A", lch: "B"}, p, {lch: (Rl, tl)})
        r4 = compare(cry, load(p), rch, lch)
        X = np.array([at.coord for r_ in L for at in r_ if at.get_name() in BB])
        expect = rmsd(X @ Rl.T + tl, X)
        check(abs(r4["lrms"] - expect) < 1e-2, f"{pdb} ligante girado 40 graus: lrms={r4['lrms']:.3f} (independente {expect:.3f}); irms={r4['irms']:.2f}")
        # 5) numeracao e cadeia errada de P1: registro deslocado (ligante deslocado ao longo da cadeia nao e' testavel aqui)
    # 6) residuos faltantes no cristal (SEQRES maior que o modelado): alinhamento por sequencia
    cry = load(DATA / "refs" / "1TAB.pdb")
    p = tmp / "1TAB_id.pdb"
    _write_renamed(cry, {"E": "A", "I": "B"}, p)
    r = compare(cry, load(p), "E", "I")
    check(r["dockq"] > 0.999, f"1TAB (inibidor parcialmente modelado) identidade: dockq={r['dockq']:.3f}, res alinhados={r['lig_aligned_res']}")
    print("\nSELFTEST:", "TUDO OK" if ok else "COM FALHAS")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("make").set_defaults(f=cmd_make)
    p = sub.add_parser("analyze")
    p.add_argument("--pred-dir", required=True, help="pasta com as saidas do boltz predict (busca recursiva)")
    p.add_argument("--out", default=str(DATA / "results"))
    p.set_defaults(f=cmd_analyze)
    sub.add_parser("selftest").set_defaults(f=cmd_selftest)
    a = ap.parse_args()
    a.f(a)
