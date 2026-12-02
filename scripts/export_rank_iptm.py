"""
export_rank_iptm.py -- exporta as classificacoes por ipTM (E1 e E2, frentes L e M) para correcao/ranking_iptm/.
SUPLEMENTAR: nao altera nenhum arquivo do ranking do manuscrito (data-b23-scoring/results/top_candidates_*.json,
outputs/ranking_final). Colunas trazem a posicao por confianca e por ipTM lado a lado.
Uso: python scripts/export_rank_iptm.py
"""
import csv, json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).parent.parent
R = ROOT / "data-b23-scoring/results"
OUT = ROOT / "correcao/ranking_iptm"
OUT.mkdir(parents=True, exist_ok=True)
FIN = {"NGGRPDAP", "GQNDS", "GGHSE", "GGKPGEP"}


def rk(v):
    o = np.argsort(-np.asarray(v), kind="stable"); r = np.empty(len(v), int); r[o] = np.arange(1, len(v) + 1); return r


def dedup(rows):
    best = {}
    for r in sorted(rows, key=lambda r: -r["confidence_score"]):
        best.setdefault(r["sequence"], r)
    return list(best.values())


for stage in ("E1", "E2"):
    allrows = []
    for F in "LM":
        d = json.loads((R / (f"b23_boltz2_{F}_scores.json" if stage == "E1" else f"b23_boltz2_E2_{F}_scores.json")).read_text())
        for sp, rows in d.items():
            rows = dedup(rows) if stage == "E1" else rows
            c = [r["confidence_score"] for r in rows]; i = [r["iptm"] for r in rows]; p = [r["complex_plddt"] for r in rows]
            rc, ri = rk(c), rk(i)
            for j, r in enumerate(rows):
                allrows.append({"front": F, "species": sp, "sequence": r["sequence"], "backbone": r.get("backbone"),
                                "rank_iptm": int(ri[j]), "rank_confidence": int(rc[j]), "iptm": round(r["iptm"], 4),
                                "confidence_score": round(r["confidence_score"], 4), "complex_plddt": round(r["complex_plddt"], 4),
                                "n_in_group": len(rows), "finalist": r["sequence"] in FIN})
    allrows.sort(key=lambda x: (x["front"], x["species"], x["rank_iptm"]))
    with open(OUT / f"ranking_iptm_{stage}.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(allrows[0])); w.writeheader(); w.writerows(allrows)
    print(stage, len(allrows), "linhas")
(OUT / "LEIA-ME.md").write_text(
"""# Classificacoes por ipTM (suplementar)

Gerado por `scripts/export_rank_iptm.py` a partir dos mesmos JSON de Boltz-2 do manuscrito. **Nao substitui o ranking do paper**
(que segue `confidence_score` e a cascata F1-F6); serve de material de resposta ao Revisor 2, ponto 2.3b.

- `ranking_iptm_E1.csv`: todos os candidatos resistentes, 1 modelo, sequencias repetidas contadas uma vez (maior confianca).
- `ranking_iptm_E2.csv`: top-10 por especie, media de 15 predicoes.
- `rank_iptm` ordena por ipTM; `rank_confidence` e' a posicao no ranking original; `finalist` marca os 4 finalistas.
- Os numeros resumidos estao em `outputs/rerank_iptm/summary.txt` (`scripts/rerank_iptm.py`).
""", encoding="utf-8")
