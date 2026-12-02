"""
rerank_iptm.py -- revisor 2, ponto 2.3b: o ranking muda se usarmos ipTM em vez de confidence_score?
Usa so dados ja existentes (Boltz-2), sem novas predicoes.

Etapas comparadas (cada uma, frentes L e M, por especie):
  E1  todos os candidatos RESISTENTE, 1 modelo (b23_boltz2_{F}_scores.json)
  E2  top-10 por especie, media de 15 predicoes (b23_boltz2_E2_{F}_scores.json)
  E3  delta pareado: candidato (E2) menos media dos controles embaralhados (b23_boltz2_E3_{F}_scores.json);
      a coluna `delta` original usa confidence; aqui recalculado com ipTM
Metricas: Spearman confidence x ipTM; o top-1 por confidence continua top-1 por ipTM?; sobreposicao top-k;
posicao dos finalistas pedidos (--finalists) sob cada metrica. Nenhum limiar novo.
Uso: python scripts/rerank_iptm.py --finalists NGGRPDAP GQNDS GGHSE GGKPGEP --out outputs/rerank_iptm
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).parent.parent
R = ROOT / "data-b23-scoring/results"


def load(name):
    return json.loads((R / name).read_text())


def rank_desc(vals):
    order = np.argsort(-np.asarray(vals), kind="stable")
    r = np.empty(len(vals), int)
    r[order] = np.arange(1, len(vals) + 1)
    return r


def spearman(a, b):
    if len(a) < 3:
        return float("nan")
    ra, rb = rank_desc(a).astype(float), rank_desc(b).astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])


def dedup(rows):
    """mesma sequencia de outro backbone conta uma vez (regra de select_top_candidates.py): mantem a de maior confianca"""
    best = {}
    for r in sorted(rows, key=lambda r: -r["confidence_score"]):
        best.setdefault(r["sequence"], r)
    return list(best.values())


def stage(rows, fin, k=10):
    c = [r["confidence_score"] for r in rows]
    i = [r["iptm"] for r in rows]
    rc, ri = rank_desc(c), rank_desc(i)
    top_c = {rows[j]["sequence"] for j in np.argsort(rc)[:k]}
    top_i = {rows[j]["sequence"] for j in np.argsort(ri)[:k]}
    t1c = rows[int(np.argmin(rc))]["sequence"]
    t1i = rows[int(np.argmin(ri))]["sequence"]
    f = {}
    for j, r in enumerate(rows):
        if r["sequence"] in fin:
            f[r["sequence"]] = (int(rc[j]), int(ri[j]))
    return {"n": len(rows), "spearman": spearman(c, i), "top1_conf": t1c, "top1_iptm": t1i,
            "top1_same": t1c == t1i, "topk_overlap": len(top_c & top_i), "k": min(k, len(rows)),
            "finalists": f}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--finalists", nargs="*", default=[])
    ap.add_argument("--out", default="outputs/rerank_iptm")
    a = ap.parse_args()
    fin = set(a.finalists)
    out = ROOT / a.out
    out.mkdir(parents=True, exist_ok=True)
    res, lines = {}, []

    for F in "LM":
        e1 = load(f"b23_boltz2_{F}_scores.json")
        e2 = load(f"b23_boltz2_E2_{F}_scores.json")
        e3 = load(f"b23_boltz2_E3_{F}_scores.json")
        for sp in e2:
            d1 = dedup(e1.get(sp, []))
            d2 = e2[sp]
            s1, s2 = stage(d1, fin), stage(d2, fin)
            # E3: delta com ipTM (candidato E2 contra media dos embaralhados do mesmo pai)
            dec = defaultdict(list)
            for r in e3.get(sp, []):
                dec[r["parent"]].append(r)
            dl = []
            for r in d2:
                ds = dec.get(r["stem"], [])
                if not ds:
                    continue
                dl.append({"sequence": r["sequence"],
                           "delta_conf": r["confidence_score"] - np.mean([x["confidence_score"] for x in ds]),
                           "delta_iptm": r["iptm"] - np.mean([x["iptm"] for x in ds]), "n_decoys": len(ds)})
            pos_c = sum(x["delta_conf"] > 0 for x in dl)
            pos_i = sum(x["delta_iptm"] > 0 for x in dl)
            both = sum((x["delta_conf"] > 0) == (x["delta_iptm"] > 0) for x in dl)
            s3 = {"n": len(dl), "delta_conf_pos": int(pos_c), "delta_iptm_pos": int(pos_i), "same_sign": int(both),
                  "spearman": spearman([x["delta_conf"] for x in dl], [x["delta_iptm"] for x in dl]),
                  "rows": dl}
            res[f"{F}/{sp}"] = {"E1": s1, "E2": s2, "E3": s3}

    def line(F, sp, st, s):
        return (f"{F} {sp:13s} {st} n={s['n']:3d} rho={s['spearman']:+.2f} top1_igual={s['top1_same']!s:5s} "
                f"top{s['k']}_comum={s['topk_overlap']}/{s['k']}")

    for key, v in res.items():
        F, sp = key.split("/")
        lines.append(line(F, sp, "E1", v["E1"]))
        lines.append(line(F, sp, "E2", v["E2"]))
        e3 = v["E3"]
        lines.append(f"{F} {sp:13s} E3 n={e3['n']:3d} rho={e3['spearman']:+.2f} delta>0: conf={e3['delta_conf_pos']} "
                     f"ipTM={e3['delta_iptm_pos']} mesmo_sinal={e3['same_sign']}")
    lines.append("")
    lines.append("Finalistas (posicao por confianca / por ipTM):")
    for key, v in res.items():
        for st in ("E1", "E2"):
            for seq, (rc, ri) in v[st]["finalists"].items():
                lines.append(f"  {key} {st} {seq}: conf #{rc}  ipTM #{ri}  (de {v[st]['n']})")
    # agregado
    for st in ("E1", "E2"):
        rhos = [v[st]["spearman"] for v in res.values() if not np.isnan(v[st]["spearman"])]
        same = sum(v[st]["top1_same"] for v in res.values())
        lines.append(f"AGREGADO {st}: rho mediano {np.median(rhos):+.2f} (min {min(rhos):+.2f}, max {max(rhos):+.2f}); "
                     f"top-1 igual em {same}/{len(res)} especie x frente")
    tot = sum(v["E3"]["n"] for v in res.values())
    sg = sum(v["E3"]["same_sign"] for v in res.values())
    pc = sum(v["E3"]["delta_conf_pos"] for v in res.values())
    pi = sum(v["E3"]["delta_iptm_pos"] for v in res.values())
    lines.append(f"AGREGADO E3: {tot} candidatos; delta>0 por confianca {pc}, por ipTM {pi}; mesmo sinal em {sg}")
    txt = "\n".join(lines)
    print(txt)
    (out / "summary.txt").write_text(txt)
    (out / "rerank_iptm.json").write_text(json.dumps(res, indent=1, default=float))


if __name__ == "__main__":
    main()
