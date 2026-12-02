# Resposta ao Revisor 2, ponto 2.3b: confidence score x ipTM (rascunho)

Script: `scripts/rerank_iptm.py`. Dados: Boltz-2 já existentes (E1: todos os resistentes, 1 modelo; E2: top-10 por espécie, média de 15 predições; E3: controles embaralhados). Saída: `outputs/rerank_iptm/summary.txt` e `rerank_iptm.json`. Nenhuma predição nova.

## Resultado (16 combinações espécie x frente)

| Etapa | Spearman confiança x ipTM (mediana, mín–máx) | Top-1 igual |
|---|---|---|
| E1 (todos os resistentes, 1 modelo) | 0,87 (0,69–0,95) | 1 de 16 |
| E2 (top-10, média de 15) | 0,69 (0,36–0,88) | 7 de 16 |
| E3 (delta contra embaralhados, 157 candidatos) | delta > 0: 123 por confiança, 108 por ipTM; mesmo sinal em 136 (87%) | n/a |

Os dois escores concordam na ordem geral, mas **não escolhem o mesmo candidato de topo**: o top-1 coincide em poucos casos. Dizer isso sem rodeio na carta.

## Finalistas sob cada métrica (posição por confiança / por ipTM)

| Finalista | Frente, espécie | E1 | E2 |
|---|---|---|---|
| NGGRPDAP | L, A. gemmatalis | 6 / 1 (de 73) | 2 / 1 (de 10) |
| GQNDS | L, O. nubilalis | 1 / 2 (de 65) | 2 / 2 (de 10) |
| GGHSE | M, S. frugiperda | 3 / 3 (de 41) | 1 / 5 (de 10) |
| GGKPGEP | M, A. gemmatalis | 2 / 3 (de 81) | 2 / 1 (de 10) |
| GGKPGEP | L, A. gemmatalis | 5 / 14 (de 73) | 7 / 7 (de 10) |
| GGHSE | L, S. frugiperda | 27 / 30 (de 41) | n/a |

Os quatro finalistas ficam entre os 5 primeiros por ipTM nas frentes em que foram escolhidos (GGHSE em E2 cai de 1 para 5 de 10, o único recuo relevante).

## Texto sugerido para a carta (EN), só o que o dado sustenta

> We thank the reviewer. We re-ranked all candidates using ipTM instead of the Boltz-2 confidence score, with existing predictions. The two scores are correlated (median Spearman 0.87 over all resistant candidates and 0.69 among the top ten per species), but they do not always select the same top candidate (identical top-1 in 7 of 16 species-front combinations among the top ten). The four finalists remain within the top five by ipTM in the fronts where they were selected. The sign of the paired delta against shuffled controls agreed in 87% of candidates (136 of 157), but fewer candidates had a positive delta by ipTM (108) than by confidence score (123). We therefore report both metrics in Supplementary Table SY and no longer present either score alone as evidence of binding.

## Antes de usar na carta (conferir)

1. **Sobreposição top-10 em E2 é trivialmente 10/10**, porque E2 já é o top-10 pela confiança. Não usar esse número. Só vale o E1.
2. **Os finalistas foram escolhidos por uma cascata (F1–F6), não só pela confiança.** O que está acima mostra a posição deles sob cada escore; não refaz a cascata. Se quiser refazer a seleção inteira com ipTM, é outro passo.
3. **Calibração:** o manuscrito diz que o ipTM acertou 10/10 na calibração; não reconferi aqui. Conferir antes de citar.
4. **1TAB e 9CT1** (Boltz vs. cristal, item 2.3a): o modelo de maior confiança estava errado; não rodei a mesma verificação para ipTM nesses casos. Dá para fazer com o `results.csv` (coluna `iptm`).
5. A frase "mesmo sinal em 87%" assume que o delta com ipTM usa os mesmos controles embaralhados da E3; é o caso no código.
