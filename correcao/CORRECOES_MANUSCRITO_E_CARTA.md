# Correções do manuscrito e da carta aos revisores (02/12/2026)

Documento de trabalho. Cada item traz: o que foi **conferido** (contra a versão que os revisores leram, `correcao/2051827_Manuscript - R1.docx`, e contra a versão de trabalho `manuscript/Frontiers_ Eulálio 2026.odt` de 02/11), o que está errado ou falta e **o texto proposto** (EN) para colar. Nada aqui foi aplicado nos manuscritos.

Regra de leitura: "R1" = versão avaliada; "atual" = .odt de trabalho. Onde não digo o contrário, as duas versões são iguais no ponto.

## 0. Quadro de situação (verificado em 02/12/2026)

| Item | Situação no manuscrito | Ação |
|---|---|---|
| 1.1 / 2.1 | **Não feito.** Título e keywords iguais; "inhibitor" aparece 93 vezes; "proteolytic stability" 6 vezes (keywords inclusas). O resumo já diz "peptide candidates" e "experimental validation is needed", mas a introdução não explica o papel dos inibidores naturais. | §1 |
| 1.2a | **Parcial.** Resultados trazem K/R 0,22% e Gly 49,4%; falta a discussão como consequência do critério. | §2 |
| 1.2b | **Parcial.** O texto admite 2 lineares e 1 cíclico polyGly sem embaralhado; não há controle alternativo. Nenhum dos 4 finalistas é polyGly. | §3 |
| 1.2c / m3 | **Não feito nos Métodos.** A entropia só aparece na Discussão. | §4 |
| 1.4 | **Inconsistência confirmada** (ver §5): a Seção 2.5 diz que o Δ não foi critério de seleção, mas a Fig. 6B inclui o Δ no posto médio. | §5 |
| 1.6 | **Parcial.** A Seção 3.3 já explica "pares sequência–alvo" (445/461 distintas) contra 527/543; falta uniformizar a legenda da Fig. 3 e o abstract. A versão "atual" acrescenta "aninhadas, não partição" nos Métodos. | §6 |
| 1.7 | **Sem erro de sinal no texto** ("−12,2" nas 2 ocorrências). Os rótulos "0./0.4" **não reproduzi** nas Figs. 5, 6 e 7 do R1. Defeitos reais vistos: legenda "passes/fails" cortada na Fig. 5C; rótulos sobrepostos na Fig. 7A; "ρ = -0.60" com hífen na Fig. 6A. | §7 |
| 2.2 | **Executado** (ver §9): o ProteinMPNN original redesenhou o receptor; teste com receptor fixo rodado. | §9 |
| 2.3a | Feito, com **ressalva nova** de contaminação de treino. | §10 |
| 2.3b | Feito (suplementar). | §11 |
| 2.7 | **Não feito.** A Discussão não compara com estudos de design de novo. 4 referências verificadas no Crossref (§12). | §12 |
| m1 | **Não feito.** Fig. 8: nomes de espécie sem itálico nos títulos. | §13 |
| m2 | **Não feito, e há problema real** (ver §14). | §14 |
| 1.3, 1.5, 2.4, 2.5, 2.6, Fig. 8 nova | Dependem da MD de 500 ns (parceiro). | §15 |

## 1. Itens 1.1 e 2.1: reenquadramento e papel dos inibidores naturais

**Título atual:** *From Natural Protease Inhibitors to De Novo Peptide Inhibitors Targeting Digestive Trypsins of Lepidopteran Pests*

**Proposto:** *Structure-guided de novo design of candidate peptides targeting digestive trypsins of lepidopteran pests: a computational prioritization study*

**Keywords:** trocar "proteolytic stability" por "cleavage-resistance motifs"; acrescentar "computational prioritization".

**Abstract.** Acrescentar ao fim de Methods: "Natural inhibitors supplied the catalytic-subsite geometry and served as positive controls for score calibration; the peptides themselves were generated de novo." Acrescentar ao fim do abstract: "No inhibitory activity or proteolytic stability was measured; the candidates are computational predictions awaiting enzymatic assays."

**Introdução (último parágrafo, antes de "Here, we hypothesize…"):** "Natural inhibitors are used here in two ways only: as the source of the catalytic subsites transferred to the target proteases, and as positive controls for calibrating the scoring. Their scaffolds were not used to build the peptides, which were generated de novo."

**Regra de vocabulário:** "inhibitor" só para os inibidores naturais; os desenhos são "candidate peptides" ou "putative binders". Trechos do R1 que ainda chamam os desenhos de inibidores (conferir e trocar):
- "designing short peptide inhibitors of digestive proteases remains challenging" (abstract);
- "effective peptide inhibitors must retain target recognition…" (Introdução);
- "a central constraint in designing peptide inhibitors for the lepidopteran gut";
- "applying these approaches to short peptide inhibitors of insect digestive proteases remains insufficiently…";
- "reliably prioritize short inhibitory peptides in this molecular context";
- "the major challenge in designing short peptide inhibitors of digestive trypsins…" (Discussão);
- "a fundamental challenge in designing peptide inhibitors of lepidopteran digestive trypsins" (Conclusão);
- "inhibitory potential of these candidates" (Conclusão, aceitável se mantiver "potential" como hipótese).
Manter "inhibitor" nas referências, em "natural inhibitors" e em "standard-mechanism inhibitors".

## 2. Item 1.2a: banir K, R, F, Y, W, L, M, A, V remove as âncoras P1 e enriquece Gly

Os números já estão em R1 (3.3): K/R em 4,3% das sequências resistentes; em 0,22% dos resíduos do conjunto L (9 resíduos, todos seguidos de Pro: 6 Arg–Pro e 3 Lys–Pro); Gly = 49,4% dos 4.060 resíduos. Parágrafo proposto para a Discussão:

> "The cleavage-resistance criterion removes K and R (trypsin P1), F, Y, W, L and M (chymotrypsin and elastase-2) and A and V (elastase-1). It therefore excludes by construction the canonical P1 residues of trypsin inhibitors, and the surviving set is enriched in glycine (49.4% of residues in the L track) and nearly devoid of K/R (0.22%, always followed by proline). This is a direct consequence of the criterion and an explicit trade-off between canonical P1–S1 recognition and predicted resistance to cleavage, not an independent finding. GGKPGEP, the only finalist carrying a basic residue, is the case that tests this trade-off: its Lys–Pro bond is the position a trypsin would have to cleave."

## 3. Item 1.2b: polyGly sem controle embaralhado

Já consta no texto: dois lineares e um cíclico polyGly não puderam ser embaralhados. Acrescentar: "None of the four finalists is a polyglycine sequence." (conferido: NGGRPDAP, GQNDS, GGHSE, GGKPGEP). Controle alternativo possível (não executado): para cada polyGly, substituir um Gly por um resíduo permitido na posição central e comparar o escore. Se não for executado, declarar como limitação: "For polyglycine candidates, which cannot be scrambled, the paired control is unavailable and their Δ is undefined."

## 4. Itens 1.2c e m3: entropia

Acrescentar na Seção 2.6 (Métodos, onde se descreve o MM-GBSA e o PRODIGY): "MM-GBSA and PRODIGY ΔG values do not include the conformational entropy of the peptide. Short, flexible linear peptides may therefore be favored or penalized unevenly in the linear-versus-cyclic comparison, and the values are used as relative descriptors only." A Discussão já tem o parágrafo sobre entropia (Genheden e Ryde 2015, Drake e Pettitt 2018, Wand e Sharp 2018); não repetir. Os 500 ns permitirão RMSF e número de clusters como proxy qualitativo (pendente, §15).

## 5. Item 1.4: Seção 2.5 contra Fig. 6B

**Confirmado.** Seção 2.5 (R1): "The Δ score was not used as a selection criterion." A Fig. 6B lista "paired Δ (E3)" como uma das seis colunas e o **posto médio a inclui**: NGGRPDAP (L) = (2 + 13 + 2 + 10 + 10 + 3) / 6 = 6,67, impresso como 6,7. Duas saídas; escolher uma:

- **A (mais simples, texto):** trocar a frase da 2.5 por "The Δ score was not used to select the candidates for molecular dynamics. It is included, with five other metrics, in the descriptive stage-wise mean rank of Figure 6B, which was not used for selection." Acrescentar a mesma ressalva na legenda da Fig. 6B.
- **B (figura):** refazer a Fig. 6B sem a coluna Δ e recalcular o posto médio (a lista dos 5 melhores de cada frente pode mudar). Exige rodar `scripts/rank_final_candidates.py`.

Recomendo A, salvo se você quiser que o Δ não influencie nenhuma classificação.

## 6. Item 1.6: 445/461 contra 527/543

R1 já diz em 3.3 que 527/543 são pares sequência–alvo e que correspondem a 445/461 sequências distintas. Falta: (i) usar "sequence–target pairs" em todo lugar em que aparecer 527/543 (abstract, Fig. 3, Tabela/Fig. 1); (ii) repetir na legenda da Fig. 3: "Counts are sequence–target pairs (527 L, 543 M); these correspond to 445 and 461 distinct sequences." A versão "atual" já traz nos Métodos que as duas frentes são "nested rather than a partition"; manter.

## 7. Item 1.7: sinal e rótulos

- "12,2": no texto aparece só como "−12,2" (2 ocorrências, ambas com sinal). Se o revisor viu "12,2" sem sinal, está numa tabela ou figura suplementar que não conferi. Procurar lá.
- Rótulos "0./0.4": **não encontrei** nas Figs. 5, 6 e 7 do R1; os eixos mostram 0,0 / 0,2 / 0,4. Pode ser artefato de renderização do PDF do revisor. Refazer as figuras com formato de casas decimais fixo.
- Defeitos que vi e vale corrigir: Fig. 5C com a legenda "passes / fails" cortada na borda; Fig. 7A com rótulos "NGGRPDAP" e "GGKPGEP" sobre a linha de 4 Å e sobre o eixo; Fig. 6A com "ρ = -0.60" em hífen (o resto usa o sinal de menos "−").

## 8. (reservado)

## 9. Item 2.2: receptor redesenhado no ProteinMPNN

**Verificado:** no pipeline original, o cabeçalho do FASTA do NGGRPDAP traz `fixed_chains=[], designed_chains=['A','B']`: o receptor foi redesenhado e o peptídeo foi amostrado condicionado a ele. O Boltz-2 usou a sequência **nativa** do receptor (conferido no YAML do NGGRPDAP; os outros 3 não foram abertos).

**Teste de sensibilidade (rodado em 02/12/2026; `scripts/sens_receptor_fixo.py`, dados em `data-sens-receptor-fixo/`):** mesmos 4 esqueletos, cadeia A (receptor) fixa e só a B desenhada (cabeçalho novo confirmado: `fixed_chains=['A'], designed_chains=['B']`), T = 0,1, ruído 0,05, sem C e X. **Diferença de delineamento que tenho de declarar:** o conjunto original tinha **30 sequências por esqueleto** (31 registros com a nativa), e o novo tem **500**; eu havia escrito antes que eram os mesmos parâmetros, e isso estava errado quanto ao número de sequências. Em seguida, Boltz-2 (receptor nativo, 3 sementes × 5 amostras = 15 predições) no finalista e nas 10 melhores sequências distintas do conjunto novo, escolhidas pelo escore do ProteinMPNN (não pelo Boltz-2).

| Finalista (esqueleto) | Finalista aparece no conjunto com receptor fixo? | Consenso original → fixo | Posição do finalista entre 11 (confiança / ipTM) | Melhor alternativa por confiança |
|---|---|---|---|---|
| NGGRPDAP (L) | 0 de 500 | GGGDSDAP → GPGDSDSP | 1º / 2º | GPGRSDSP, 0,925 contra 0,936 do finalista |
| GQNDS (L) | 0 de 500 | GDNSS → GSDSS | 1º / 1º | GSGSG, 0,894 contra 0,922 |
| GGHSE (M) | **241 de 500** | GGHSV → GGHSE | 3º / 5º | GGHSV, 0,933 contra 0,902 (acima do finalista) |
| GGKPGEP (M) | 0 de 500 | GGKAGKP → GGRGGLP | 3º / 1º | GGKGGTP, 0,930 contra 0,928 (acima do finalista) |

Distância de Jensen–Shannon média por posição entre os dois conjuntos: 0,31 a 0,37. Sequências distintas no conjunto novo: 78, 44, 16 e 56 (de 500).

**Leitura honesta:** o redesenho do receptor mudou **quais sequências são amostradas**: 3 dos 4 finalistas não são regenerados com o receptor fixo, mesmo em 500 amostras; só o GGHSE é, em 48%. Mas **o nível dos escores do Boltz-2 não mudou**: com o receptor nativo, as alternativas pontuam de forma comparável, e em dois esqueletos algumas pontuam mais que o finalista (GGHSV e GGHSY no GGHSE; GGKGGTP e GGRGGQP no GGKPGEP). Os finalistas ficam em 1º a 3º por confiança entre 11. **Viés a declarar:** os finalistas foram escolhidos originalmente por escore alto do Boltz-2, e as novas sequências foram escolhidas pelo escore do ProteinMPNN, então a comparação favorece os finalistas. **Ressalvas:** (i) as sequências do conjunto novo **não passaram pelo critério anticlivagem**, então várias têm R, L ou Y (por exemplo GPGRSDSP, GPGLPDSP, GGHSY); (ii) o escore do ProteinMPNN do conjunto original cobre as duas cadeias e o do novo só a B, então não são comparáveis e não os comparei; (iii) n = 4 esqueletos.

Conclusão para a carta: os finalistas não parecem artefato de resíduos do receptor que não existem nos alvos, porque o Boltz-2 os re-dobra com a sequência nativa e eles pontuam entre os melhores das alternativas, mas **também não são claramente melhores que as alternativas geradas com receptor fixo**. Isso reforça enquadrar a lista como priorização e não como "os melhores".

Texto de Métodos proposto (2.3, onde está o ProteinMPNN): "In the generative step, ProteinMPNN was run on the RFdiffusion complex without fixing the receptor chain, so both chains were redesigned; only the peptide chain was retained. All candidates were then re-folded with Boltz-2 using the native receptor sequence, so the receptor redesign does not enter the scores. As a sensitivity test, we repeated the sequence design with the receptor fixed (500 sequences per backbone, versus 30 in the original run) (Supplementary Table SZ)."

## 10. Item 2.3a: Boltz-2 contra cristais (com ressalva nova)

Tabela e texto em `RESPOSTA_2.3a_Boltz_vs_cristal.md`. **Achado novo (verificado no RCSB):** 2PTC (1983), 1AVW (1998), 1SFI (1999) e 1TAB (1992) foram liberadas antes do corte de treino do Boltz-2 (2023-06-01, segundo fontes secundárias; o artigo original não foi localizado), então os acertos do BPTI, SFTI-1 e SKTI são provavelmente recordação do treino. Os três complexos posteriores ao corte deram: 8UO7 DockQ 0,65 (média), 8WK1 0,67 (média), 9CT1 0,05 (incorreta; melhor dos 15 modelos 0,90). A carta deve apresentar isso; ver o texto corrigido no arquivo.

**Código do SKTI:** o Métodos cita 1AVU, que no RCSB é o **inibidor livre** (STI); usei 1AVW, o **complexo com tripsina suína**, porque a comparação exige o complexo. Para a calibração do manuscrito (que só usa a sequência) 1AVU é aceitável; na análise de pose citar 1AVW (mesma publicação, Song e Suh 1998, J. Mol. Biol., doi:10.1006/jmbi.1997.1469, conferido no RCSB; ambas liberadas em 28/10/1998). Também: 1BBI (citado nos Métodos) é uma estrutura de RMN do inibidor livre; o complexo que usei é 1TAB.

## 11. Item 2.3b: confiança contra ipTM

Em `RESPOSTA_2.3b_ipTM.md` e `correcao/ranking_iptm/`. O ranking do manuscrito não muda. **Conferência pedida:** "ipTM 10/10 na calibração" está **correto**: recontei a Tabela 2 do R1: confiança 10/10, ipTM 10/10, pLDDT 10/10, RMSD 9/10 (única exceção: *S. frugiperda*–EcTI). Atenção: a menor margem de ipTM é SKTI com *S. frugiperda*, 0,711 contra 0,706 (diferença de 0,005), então "10/10" é verdadeiro mas com uma margem mínima; o texto já cita isso.

## 12. Item 2.7: comparação com estudos de design de novo

Parágrafo para a Discussão. **Referências verificadas no Crossref (DOI, título, revista, ano):**
1. Cao L. et al. (2022) *Design of protein-binding proteins from the target structure alone*. Nature. doi:10.1038/s41586-022-04654-9
2. Bennett N. R. et al. (2023) *Improving de novo protein binder design with deep learning*. Nat. Commun. doi:10.1038/s41467-023-38328-5
3. Bhardwaj G. et al. (2022) *Accurate de novo design of membrane-traversing macrocycles*. Cell. doi:10.1016/j.cell.2022.07.019
4. Pacesa M. et al. (2025) *One-shot design of functional protein binders with BindCraft*. Nature. doi:10.1038/s41586-025-09429-6

Já estão no manuscrito: Watson et al. 2023 (RFdiffusion), Rettie et al. 2025 (macrociclos), Dauparas et al. 2022 (ProteinMPNN). **Eu verifiquei só que os 4 trabalhos existem com esses metadados. Não li os artigos aqui**; antes de citar, confirme em cada um o que foi validado experimentalmente e com que afinidade, e ajuste a frase. Esqueleto do parágrafo (a completar com o que você confirmar):

> "De novo binder design has recently produced experimentally characterized binders to protein targets (Cao et al., 2022; Bennett et al., 2023; Pacesa et al., 2025) and macrocyclic peptides (Bhardwaj et al., 2022; Rettie et al., 2025). Those studies measured binding experimentally; ours does not, and relies on co-folding confidence, short simulations and MM-GBSA. Moreover, the targets and binder sizes differ (proteins of tens to hundreds of residues versus peptides of 5–8 residues designed here to occupy S1), so their success rates cannot be transferred to our candidates."

Limite: nenhum desses é um estudo de inibidor de protease de inseto; procurar, em outra busca, estudos de peptídeos desenhados contra proteases com Ki medido, se quiser a comparação mais próxima.

## 13. Item m1: itálico nas espécies (Fig. 8)

Confirmado: os títulos dos painéis da Fig. 8 ("A. gemmatalis", "O. nubilalis", "S. frugiperda") estão sem itálico. Será refeita de qualquer forma com as estruturas representativas dos clusters (§15); usar itálico nos títulos e na legenda.

## 14. Item m2: N-terminal dos lineares em pH 10

**Problema real, conferido nos `build_report.json` do servidor:** todos os lineares dos 10 ns foram montados com N-terminal **carregado** (NH3+): 24 sem o campo (versão antiga do script) e 12 com `nterm_neutral = False`; nenhum com N-terminal neutro. A Seção 2.6 do R1 diz o mesmo ("NH₃⁺ and COO⁻ termini at both pH values"). Em pH 10 o α-amino (pKa médio ~7,7; Grimsley, Scholtz e Pace 2009, Protein Sci. 18:247–251, doi:10.1002/pro.19, verificado no Crossref; o Crossref data a publicação online em 2008) estaria predominantemente neutro. A referência **não está** no R1. Texto proposto (Métodos 2.6 e limitação na Discussão):

> "Linear peptides were simulated with charged termini (NH₃⁺ and COO⁻) at both pH values. At pH 10.0 the α-amino group (mean pKa of about 7.7 in folded proteins; Grimsley et al., 2009) would be predominantly neutral, so the charged N-terminus is a limitation of the 10 ns simulations of linear peptides at that pH. In the 500 ns simulations, the N-terminus was set to the neutral form at pH 10.0."

**Atenção, decisão sua:** o pacote da MD de 500 ns usa N-terminal neutro em pH 10 nos 2 lineares (`nterm=auto`). Isso responde ao revisor, mas quebra a comparação direta com os 10 ns nesses dois peptídeos. Se preferir comparabilidade, trocar para `charged` em `md_500ns_parceiro/scripts/prepare_system.sh` e declarar a limitação. (Corrigi o README do pacote, que afirmava, errado, que o manuscrito usou o estado neutro.)

## 15. Dependem da MD de 500 ns (parceiro)

1.3 (dependência da distância inicial: fração de réplicas em S1, tempo de residência); 1.5 (embaralhados, não estão no pacote); 2.4 (RMSD, ocupância por bloco, convergência, H-bonds, contatos, clusters, RMSF; Fig. 8 nova com estruturas representativas); 2.5 (MM-GBSA nos 500 ns, parâmetros descritos, peso rebaixado ou fora do escore; seguir `trjconv -pbc mol -center` antes do gmx_MMPBSA); 2.6 (GORE1/GORE2 como controles positivos, não estão no pacote); reescrita das Seções 3.5–3.8 e do abstract com os números novos.

## 16. Antes de submeter

- Corte de treino do Boltz-2: 2023-06-01 vem de fontes secundárias (blog e página de projeto); o artigo original do Boltz-2 não foi localizado. Conferir no artigo (Passaro et al., 2025, já citado) antes de afirmar na carta.
- Rodar o cruzamento citações × referências depois de inserir Cao, Bennett, Bhardwaj, Pacesa e Grimsley (regra do projeto).
- Auditoria de números contra os JSONs e versão com alterações marcadas.
