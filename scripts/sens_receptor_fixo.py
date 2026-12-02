"""
sens_receptor_fixo.py -- revisor 2, ponto 2.2: o redesenho do receptor no ProteinMPNN afeta os candidatos?
No pipeline original o ProteinMPNN rodou sobre o complexo RFdiffusion sem fixar cadeia (cabecalho do FASTA:
fixed_chains=[], designed_chains=['A','B']), ou seja, o receptor foi redesenhado e o peptideo foi amostrado
condicionado a ele. Aqui: mesmos 4 esqueletos e mesmos T=0,1, ruido 0,05, omit CX; mudancas = cadeia A (receptor,
sequencia nativa) FIXA, so a B desenhada, e 500 sequencias por esqueleto (o conjunto original tinha 30). Depois, Boltz-2 (receptor nativo,
como no manuscrito) no finalista + as N melhores sequencias distintas do novo conjunto.

Subcomandos:
  mpnn     roda o ProteinMPNN com receptor fixo nos 4 esqueletos     -> OUT/mpnn/<ID>/seqs/*.fa
  yaml     escolhe finalista + top-N distintas e escreve os YAML do Boltz-2 -> OUT/boltz_yaml/*.yaml, manifest.json
  analyze  compara sequencias (original x receptor fixo) e escores Boltz-2 -> OUT/results.json, summary.txt
Uso (servidor, na raiz do repo): python scripts/sens_receptor_fixo.py mpnn|yaml|analyze [--out data-sens-receptor-fixo]
"""
import argparse, glob, json, math, subprocess, sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).parent.parent
MPNN = Path.home() / "ProteinMPNN"
# finalista -> (espécie, comprimento, design, frente do YAML, sequência)
FIN = {
    "NGGRPDAP_L": ("Agemmatalis", 8, 0, "L", "NGGRPDAP"),
    "GQNDS_L": ("Onubilalis", 5, 9, "L", "GQNDS"),
    "GGHSE_M": ("Sfrugiperda", 5, 7, "M", "GGHSE"),
    "GGKPGEP_M": ("Agemmatalis", 7, 9, "M", "GGKPGEP"),
}


def parse_fa(path):
    """lista de (cabecalho, sequencia_do_peptideo); o 1o registro e' a sequencia nativa do esqueleto."""
    out, h, s = [], None, []
    for l in Path(path).read_text().splitlines():
        if l.startswith(">"):
            if h is not None:
                out.append((h, "".join(s)))
            h, s = l[1:], []
        else:
            s.append(l.strip())
    if h is not None:
        out.append((h, "".join(s)))
    return [(h, q.replace("-", "").split("/")[-1]) for h, q in out]


def score_of(h):
    for t in h.split(","):
        t = t.strip()
        if t.startswith("score="):
            return float(t[6:])
    return None


def orig_fa(sp, L, k):
    return ROOT / f"outputs/b23_campaign_{sp}/proteinmpnn/mpnn_out/len{L}_design_{k}/seqs/design_{k}.fa"


def cmd_mpnn(a):
    out = ROOT / a.out / "mpnn"
    for id_, (sp, L, k, front, seq) in FIN.items():
        bb = ROOT / f"outputs/b23_campaign_{sp}/rfdiffusion/len_{L}/design_{k}.pdb"
        d = out / id_
        if list((d / "seqs").glob("*.fa")):
            print(id_, "ja feito"); continue
        (d / "in").mkdir(parents=True, exist_ok=True)
        subprocess.run(["cp", str(bb), str(d / "in" / f"design_{k}.pdb")], check=True)
        h = MPNN / "helper_scripts"
        subprocess.run([sys.executable, str(h / "parse_multiple_chains.py"), "--input_path", str(d / "in"),
                        "--output_path", str(d / "parsed.jsonl")], check=True)
        subprocess.run([sys.executable, str(h / "assign_fixed_chains.py"), "--input_path", str(d / "parsed.jsonl"),
                        "--output_path", str(d / "assigned.jsonl"), "--chain_list", "B"], check=True)
        subprocess.run([sys.executable, str(MPNN / "protein_mpnn_run.py"), "--jsonl_path", str(d / "parsed.jsonl"),
                        "--chain_id_jsonl", str(d / "assigned.jsonl"), "--out_folder", str(d),
                        "--num_seq_per_target", "500", "--sampling_temp", "0.1", "--backbone_noise", "0.05",
                        "--omit_AAs", "CX", "--batch_size", "25", "--seed", "37"], check=True)
        fa = next((d / "seqs").glob("*.fa"))
        print(id_, fa.name, "|", fa.read_text().splitlines()[0][:160])


def cmd_yaml(a):
    out = ROOT / a.out
    (out / "boltz_yaml").mkdir(parents=True, exist_ok=True)
    manifest = {}
    for id_, (sp, L, k, front, seq) in FIN.items():
        recs = parse_fa(next((out / "mpnn" / id_ / "seqs").glob("*.fa")))[1:]
        recs = sorted([(score_of(h), q) for h, q in recs if len(q) == len(seq)])
        seen, chosen = set(), []
        for s, q in recs:
            if q not in seen and q != seq:
                seen.add(q); chosen.append((s, q))
            if len(chosen) == a.top:
                break
        # receptor e MSA: do YAML do manuscrito (mesma sequencia nativa)
        tmpl = next((ROOT / f"data-b23-scoring/results/boltz_yaml_E2_{front}/{sp}").glob("*.yaml")).read_text().splitlines()
        rseq = next(l.split(":", 1)[1].strip() for l in tmpl if l.strip().startswith("sequence:"))
        msa = next(l.split(":", 1)[1].strip() for l in tmpl if l.strip().startswith("msa:") and "empty" not in l)
        cyc = "      cyclic: true\n" if front == "M" else ""
        items = [("finalista", None, seq)] + [(f"fixo{r}", s, q) for r, (s, q) in enumerate(chosen, 1)]
        for tag, s, q in items:
            stem = f"{id_}__{tag}"
            (out / "boltz_yaml" / f"{stem}.yaml").write_text(
                "version: 1\nsequences:\n  - protein:\n      id: A\n"
                f"      sequence: {rseq}\n      msa: {msa}\n  - protein:\n      id: B\n"
                f"      sequence: {q}\n{cyc}      msa: empty\n")
            manifest[stem] = {"id": id_, "tag": tag, "sequence": q, "mpnn_score": s, "species": sp, "front": front}
        print(id_, "finalista +", len(chosen), "sequencias distintas do conjunto com receptor fixo")
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1))


def js(p, q):
    p, q = np.asarray(p, float), np.asarray(q, float)
    m = (p + q) / 2
    f = lambda x, y: float(np.sum([a * math.log(a / b, 2) for a, b in zip(x, y) if a > 0]))
    return math.sqrt((f(p, m) + f(q, m)) / 2)


AA = "ACDEFGHIKLMNPQRSTVWY"


def freq(seqs, L):
    M = np.zeros((L, 20))
    for s in seqs:
        for i, c in enumerate(s):
            if c in AA:
                M[i, AA.index(c)] += 1
    return M / max(M.sum(1, keepdims=True).max(), 1) if M.sum() else M


def cmd_analyze(a):
    out = ROOT / a.out
    man = json.loads((out / "manifest.json").read_text())
    res = {}
    for id_, (sp, L, k, front, seq) in FIN.items():
        o = [(score_of(h), q) for h, q in parse_fa(orig_fa(sp, L, k))[1:]]
        f = [(score_of(h), q) for h, q in parse_fa(next((out / "mpnn" / id_ / "seqs").glob("*.fa")))[1:]]
        so, sf = [q for _, q in o], [q for _, q in f]
        n = len(seq)
        po, pf = freq(so, n), freq(sf, n)
        pos_js = [js(po[i], pf[i]) for i in range(n)]
        co = Counter(so); cf = Counter(sf)
        rank = lambda recs: next((i + 1 for i, (_, q) in enumerate(sorted(recs)) if q == seq), None)
        res[id_] = {"n_orig": len(so), "n_fixo": len(sf), "distintas_orig": len(co), "distintas_fixo": len(cf),
                    "finalista_em_orig": co.get(seq, 0), "finalista_em_fixo": cf.get(seq, 0),
                    "rank_finalista_orig": rank(o), "rank_finalista_fixo": rank(f),
                    "frac_fixo_tambem_em_orig": round(sum(q in co for q in cf) / max(len(cf), 1), 3),
                    "JS_medio_por_posicao": round(float(np.mean(pos_js)), 3),
                    "consenso_orig": "".join(AA[int(np.argmax(po[i]))] for i in range(n)),
                    "consenso_fixo": "".join(AA[int(np.argmax(pf[i]))] for i in range(n)),
                    "media_score_mpnn_orig": round(float(np.mean([s for s, _ in o])), 3),
                    "media_score_mpnn_fixo": round(float(np.mean([s for s, _ in f])), 3)}
    # Boltz-2
    bz = {}
    for js_ in glob.glob(str(out / "boltz_out" / "seed*" / "**" / "confidence_*_model_*.json"), recursive=True):
        stem = Path(js_).name.split("confidence_")[1].rsplit("_model_", 1)[0]
        d = json.loads(Path(js_).read_text())
        bz.setdefault(stem, []).append((d["confidence_score"], d["iptm"], d["complex_plddt"]))
    for stem, v in bz.items():
        m = man[stem]; v = np.array(v)
        res[m["id"]].setdefault("boltz", {})[m["tag"]] = {"sequence": m["sequence"], "n": len(v),
            "conf": round(float(v[:, 0].mean()), 4), "iptm": round(float(v[:, 1].mean()), 4),
            "plddt": round(float(v[:, 2].mean()), 4), "mpnn_score": m["mpnn_score"]}
    (out / "results.json").write_text(json.dumps(res, indent=1))
    L = []
    for id_, r in res.items():
        L.append(f"== {id_}: original {r['distintas_orig']}/{r['n_orig']} distintas, receptor fixo {r['distintas_fixo']}/{r['n_fixo']}; "
                 f"finalista nas sequencias: original {r['finalista_em_orig']}x (rank {r['rank_finalista_orig']}), fixo {r['finalista_em_fixo']}x (rank {r['rank_finalista_fixo']}); "
                 f"JS por posicao {r['JS_medio_por_posicao']}; consenso {r['consenso_orig']} -> {r['consenso_fixo']}")
        b = r.get("boltz", {})
        for tag, x in sorted(b.items(), key=lambda t: (t[0] != "finalista", t[0])):
            L.append(f"   {tag:10s} {x['sequence']:10s} n={x['n']:2d} conf={x['conf']:.3f} ipTM={x['iptm']:.3f} pLDDT={x['plddt']:.3f}")
        if "finalista" in b:
            ranks = sorted(b, key=lambda t: -b[t]["conf"]); ri = sorted(b, key=lambda t: -b[t]["iptm"])
            L.append(f"   posicao do finalista entre {len(b)}: por conf #{ranks.index('finalista')+1}, por ipTM #{ri.index('finalista')+1}")
    t = "\n".join(L); print(t); (out / "summary.txt").write_text(t)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cmd", choices=["mpnn", "yaml", "analyze"])
    ap.add_argument("--out", default="data-sens-receptor-fixo")
    ap.add_argument("--top", type=int, default=10)
    a = ap.parse_args()
    {"mpnn": cmd_mpnn, "yaml": cmd_yaml, "analyze": cmd_analyze}[a.cmd](a)
