# Resposta ao Revisor 2, ponto 2.3a (rascunho, só resultados confirmados)

Fonte dos números: `data-boltz-vs-crystal/results/results.csv` (servidor). Boltz-2, 3 sementes x 5 amostras = 15 modelos por complexo, só sequências como entrada. Modelo de maior confiança de cada complexo, superposto no backbone do receptor. Métricas CAPRI: L-rms, i-rms, fnat, DockQ.

## Texto para a carta (EN)

> We thank the reviewer for this point. To test whether Boltz-2 reproduces experimental binding modes of trypsin–inhibitor complexes, we predicted three crystallographic complexes from sequence alone and compared the top-ranked model with the deposited structure (CAPRI criteria).
>
> | Complex | DockQ | CAPRI class | Ligand RMSD (Å) | Interface RMSD (Å) | fnat | P1 residue in S1 |
> |---|---|---|---|---|---|---|
> | Bovine trypsin–BPTI (2PTC) | 0.98 | high | 0.75 | 0.22 | 0.97 | yes |
> | Trypsin–SFTI-1 (1SFI) | 0.98 | high | 0.75 | 0.33 | 1.00 | yes |
> | Trypsin–Kunitz-type inhibitor (1AVW) | 0.94 | high | 1.39 | 0.55 | 0.97 | yes |
>
> In all three cases the top-ranked model reproduced the interface and placed the P1 side chain in the specificity pocket. Two of these complexes (2PTC, 1SFI) were also the source of the subsite templates used in this work, so this comparison shows that the model recovers known binding modes; it does not by itself demonstrate generalisation to new sequences. We now state this in Methods 2.x and in the Discussion. The comparison is added as Supplementary Table SX.

## Limitações a declarar (não omitir)

1. **Os testes cobrem inibidores canônicos de tamanho grande ou o SFTI-1, não peptídeos lineares curtos de novo.** Esta validação não prova que a pose de GGKPGEP, NGGRPDAP etc. está correta. A MD de 500 ns é que testa isso.
2. **Falhas no mesmo teste.** O BBI (1TAB) falhou no modelo de maior confiança (DockQ 0,05, P1 errado) com confiança alta (0,915), e o 9CT1 também (DockQ 0,05). O BBI é um dos seis inhibidores do Métodos 2.2. Se a carta mencionar só os três acertos, o revisor pode checar o BBI e ver que foi omitido. Recomendo uma frase na carta: "In two further complexes (1TAB, 9CT1) the top-ranked model was incorrect (DockQ 0.05), showing that the confidence score alone does not always select the correct pose; we therefore treat the Boltz-2 poses as hypotheses, to be tested by MD." Isso também sustenta o item 2.3b e a decisão de não confiar só no escore.
3. **Fora da carta por não estarem confirmados:** 8UO7 (microviridina, DockQ 0,65, ligações não canônicas), 8WK1 (0,67), e qualquer afirmação de "estruturas pós-corte de treino" (corte do Boltz-2 não verificado). P1 de 8WK1 e 9CT1 ficou "n/d" (causa não investigada).
4. Antes de submeter: conferir se o código PDB do SKTI no Métodos é 1AVU e o usado aqui é 1AVW (entradas distintas). Citar o que foi realmente usado.
