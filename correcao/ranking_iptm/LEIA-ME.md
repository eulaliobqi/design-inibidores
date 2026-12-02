# Classificacoes por ipTM (suplementar)

Gerado por `scripts/export_rank_iptm.py` a partir dos mesmos JSON de Boltz-2 do manuscrito. **Nao substitui o ranking do paper**
(que segue `confidence_score` e a cascata F1-F6); serve de material de resposta ao Revisor 2, ponto 2.3b.

- `ranking_iptm_E1.csv`: todos os candidatos resistentes, 1 modelo, sequencias repetidas contadas uma vez (maior confianca).
- `ranking_iptm_E2.csv`: top-10 por especie, media de 15 predicoes.
- `rank_iptm` ordena por ipTM; `rank_confidence` e' a posicao no ranking original; `finalist` marca os 4 finalistas.
- Os numeros resumidos estao em `outputs/rerank_iptm/summary.txt` (`scripts/rerank_iptm.py`).
