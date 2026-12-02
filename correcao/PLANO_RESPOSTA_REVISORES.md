# Plano de resposta aos revisores — Manuscrito 2051827 (Frontiers)

Decisão: reenquadrar o texto como **estudo computacional de priorização** (sem "inibidores", sem "estabilidade proteolítica" afirmada) **e** adicionar MD de 500 ns com o parceiro para os finalistas.

Legenda: **[TEXTO]** só edição · **[CALC]** cálculo/análise com dados já existentes · **[MD]** depende das novas simulações · **[VERIFICAR]** não conferi no manuscrito, checar antes de escrever na carta.

> **Status (02/12/2026, informado pelo usuário):** todas as questões dos revisores estão resolvidas, **exceto as que dependem da MD** (1.3, 1.5, 2.4, 2.5, 2.6 e a Fig. 8 nova). Não verifiquei as demais contra o manuscrito; o que foi feito por mim nesta sessão foi 2.3a (Boltz-2 x cristal) e 2.3b (ipTM, suplementar). Pacote da MD: `md_500ns_parceiro/`.

---

## 0. Especificação das simulações (enviar ao parceiro)

Atende R1.3 e R2.4/R2.5 de uma vez. Definir antes de rodar, para não precisar repetir.

| Item | Proposta |
|---|---|
| Sistemas | 4 finalistas: NGGRPDAP (A. gemmatalis), GQNDS (O. nubilalis), GGHSE (S. frugiperda, cíclico), GGKPGEP (A. gemmatalis, cíclico) |
| Réplicas | 3 sementes independentes por sistema (velocidades novas) |
| Duração | 500 ns por réplica (descartar equilíbrio; analisar convergência com blocos) |
| pH / protonação | pH 10,0 como principal (condição do intestino). Se o orçamento permitir, pH 8,2 em 1 réplica por sistema; senão, declarar como limitação |
| Controles negativos | Embaralhado (composição igual) de cada finalista, ao menos 1 réplica de 500 ns, mesmo protocolo |
| Controles positivos | GORE1 e GORE2 (R2.6) contra A. gemmatalis e S. frugiperda, ao menos 1 réplica cada. Ki medidos já existem (0,49/0,10 mM em A. gemmatalis; 1,41/0,49 em S. frugiperda — não misturar) |
| Campo de força | Igual ao já usado (CHARMM36), para a comparação com os 10 ns ser legítima |
| Saída exigida | Trajetórias completas (≥ 1 frame/100 ps), com PBC tratado e peptídeo desempacotado antes de qualquer RMSD |

Custo: 12 corridas dos finalistas + controles. Combinar com o parceiro a ordem de prioridade (finalistas primeiro).

---

## 1. Revisor 1

| # | Pedido | Resposta | Tipo |
|---|---|---|---|
| 1.1 | Sem ensaio, não chamar de "inibidores"; ou trazer dados bioquímicos ou reenquadrar | Reenquadrar. Título, keywords, abstract, introdução e conclusão: "candidate peptides", "putative binders". Remover "proteolytic stability" das keywords e trocar por "predicted resistance to cleavage motifs". Dizer explicitamente que não há validação experimental e que os ensaios são o próximo passo | TEXTO |
| 1.2a | Banir KRFYWLMAV remove âncoras P1 e enriquece Gly | Concordar e explicar na Discussão como consequência direta do critério. Os dados já citam 4,3% de K/R e 49,4% de Gly em L (checar o 85,9% no conjunto cíclico discordante). Apresentar como trade-off assumido, e o GGKPGEP (único com K) como o caso que o testa | TEXTO + CALC |
| 1.2b | PolyGly sem controle embaralhado válido | Já consta que 2 lineares e 1 cíclico são polyGly não embaralháveis. Propor controle alternativo: substituição de um resíduo (Gly→Ala em posição fixa) ou polyGly de mesmo comprimento em outra posição de ancoragem. Se não der, declarar como limitação e excluir polyGly dos finalistas (já são excluídos? **[VERIFICAR]**) | CALC/TEXTO |
| 1.2c | Entropia conformacional | Já existe parágrafo na Discussão. Acrescentar no Métodos que ΔG do MM-GBSA/PRODIGY não inclui entropia, e que lineares curtos e flexíveis tendem a ser favorecidos mal ou bem na comparação linear × cíclico. Os 500 ns permitem estimar flexibilidade (RMSF, nº de clusters) como proxy qualitativo | TEXTO + MD |
| 1.3 | Dependência da distância inicial (ρ = −0,63; 0/39 acima de 4 Å) e sem diferença entre pHs | Os 500 ns × 3 sementes são a resposta direta. Reportar: fração de réplicas em que o peptídeo permanece/entra em S1, tempo de residência, e se o resultado depende da pose inicial. Manter cautela em pH, K/R-Pro × Gly-K/R e "near-attack" | MD |
| 1.4 | Seção 2.5 diz que Δ pareado não é usado, mas 3.6/Fig. 6B usa | Inconsistência confirmada na legenda da Fig. 6B ("paired Δ score (E3)"). Ler a 2.5 e a 3.6 e deixar uma só versão: ou o Δ entra no ranking (corrigir 2.5), ou sai da Fig. 6B | TEXTO **[VERIFICAR 2.5]** |
| 1.5 | Mais embaralhados quando possível | Gerar 3 embaralhados por finalista na MD longa (o ideal) ou, no mínimo, 1 | MD |
| 1.6 | 445/461 versus 527/543 | Definir uma vez na 3.3 e na legenda da Fig. 1: sequências distintas (445/461) versus pares sequência–alvo (527/543). Usar o termo escolhido de forma uniforme | TEXTO |
| 1.7 | −12,2 versus 12,2; rótulos "0./0.4" nas Figs. 5 e 7 | Procurar o 12,2 sem sinal (no texto atual, 3.6, o sinal está correto; checar tabelas e figuras). Refazer as Figs. 5 e 7 com rótulos inteiros e vírgula/ponto uniforme | TEXTO + figuras |

---

## 2. Revisor 2

### Maiores

| # | Pedido | Resposta | Tipo |
|---|---|---|---|
| 2.1 | Papel dos inibidores naturais pouco claro | Concordar. Dizer em uma frase no abstract e na introdução: inibidores naturais = fonte de subsítios catalíticos e de calibração do escore, **não** de esqueleto; peptídeos são de novo. Ajustar o título, por exemplo: *Structure-guided de novo design of candidate peptides targeting digestive trypsins of lepidopteran pests: a computational prioritization study* | TEXTO |
| 2.2 | Por que o receptor foi redesenhado no ProteinMPNN | Duas frentes: (a) justificar, porque o ProteinMPNN com receptor livre não define o passo final, já que todos os candidatos foram re-co-dobrados e pontuados no Boltz-2 com a sequência real de cada receptor, o que filtra possíveis ajustes a resíduos inexistentes nos alvos **[VERIFICAR que o Boltz-2 usou a sequência nativa]**; (b) teste de sensibilidade barato: reanalisar os 4 finalistas (ou uma amostra) com o receptor fixo e ver se o Boltz-2 mantém a pose. Se o resultado piorar, dizer | TEXTO + CALC |
| 2.3a | Boltz-2 reproduz os modos de ligação experimentais? | Usar os complexos cristalográficos que já serviram ao subsite transfer (ex. 2PTC, BPTI–tripsina). Rodar o Boltz-2 só com sequências e calcular RMSD do ligante/interface (e DockQ) contra o cristal. Adicionar painel à Fig. 2 ou Tabela suplementar. Se alguns falharem, relatar | CALC |
| 2.3b | Por que o confidence score e não o ipTM | O ipTM teve 10/10 na calibração. Escolher: (i) justificar com o confidence score, que combina ipTM e pLDDT e é menos sensível a tamanho; ou (ii) refazer o ranking com ipTM e mostrar que o resultado se mantém ou muda. A (ii) é só recalcular com os dados existentes e é a mais segura | CALC |
| 2.4 | MD ≥ 100 ns, 3 réplicas, convergência, H-bonds, contatos, clusters, estruturas representativas | Resposta direta com os 500 ns × 3. Pacote de análise: RMSD do peptídeo e do complexo, distância âncora–Asp189, ocupância S1 por bloco, convergência (blocos, diferença entre réplicas), ocupância de H-bonds, mapa de contatos por resíduo, clusterização (centroide), RMSF. **Substituir a Fig. 8 pelas estruturas representativas dos clusters**; manter a pose inicial do Boltz-2 como painel secundário | MD |
| 2.5 | MM-GBSA entrou no ranking mesmo favorecendo naturais só em 4/10; 2 ns de calibração | Reconhecer. Recalcular MM-GBSA nos 500 ns (últimos blocos, por réplica) com convergência e variabilidade; descrever parâmetros (modelo GB, força iônica, dielétrico, frames, intervalo). Rebaixar o peso do MM-GBSA no ranking, ou reportá-lo sem entrar no escore agregado, e dizer que acompanha o tamanho da interface (ρ = −0,93). **Seguir a regra do projeto:** gmx_MMPBSA com `trjconv -pbc mol -center` antes, python 3.11 | MD |
| 2.6 | Por que GORE1/GORE2 ficaram fora | Incluir como controle positivo (ver seção 0). Mostra se o pipeline recupera peptídeos curtos já validados. Se não recuperar, relatar como limitação do pipeline. Atenção às espécies dos Ki | MD |
| 2.7 | Comparar com estudos de design de novo de peptídeos inibidores | Acrescentar um parágrafo na Discussão com 4–6 estudos, priorizando os que têm validação experimental. **Buscar via Crossref/PubMed antes de citar** (regra do projeto: nenhuma referência sem verificação); rodar o cruzamento citações × referências depois | TEXTO + busca |

### Menores

| # | Pedido | Resposta | Tipo |
|---|---|---|---|
| m1 | Itálico nas espécies da Fig. 8 | Refazer a figura (será trocada de qualquer forma pela 2.4); itálico também na legenda | figura |
| m2 | Protonação do N-terminal dos lineares em pH 10 | Conferir o que foi feito no setup (pKa do α-amino perto de 8 faz com que a forma neutra predomine em pH 10). Descrever e justificar no Métodos; se houve protonação fixa, dizer **[VERIFICAR o setup]** | TEXTO |
| m3 | Declarar a omissão de entropia | Frase no Métodos 2.7 (já planejada em 1.2c) | TEXTO |

---

## 3. Ordem de execução

1. **Já, em paralelo:** enviar a especificação da seção 0 ao parceiro e abrir os cálculos que não dependem da MD: 2.3a (Boltz-2 × cristal), 2.3b (ranking por ipTM), 2.2 (receptor fixo), 1.7 (figuras).
2. **Enquanto a MD roda:** reenquadramento do texto (1.1, 2.1), correção 1.4, definição 1.6, Métodos (m2, m3), parágrafo da Discussão com a busca bibliográfica (2.7).
3. **Quando as trajetórias chegarem:** pacote de análise 2.4, MM-GBSA 2.5, Fig. 8 nova, reescrita de 3.5–3.8 e do abstract com os números novos.
4. **Fechamento:** auditoria de números contra os JSONs de resultados, cruzamento citações × referências, versão com alterações marcadas e carta ponto a ponto (reaproveitar as tabelas acima).

## 4. Riscos

- **O resultado da MD pode mudar o ranking.** Se algum finalista sair do bolso nas réplicas (como VRRPR em trabalho anterior), o texto precisa acompanhar. Não decidir os finalistas antes.
- **Controles positivos podem falhar.** Se o pipeline não recuperar GORE1/GORE2, isso entra como limitação.
- **PolyGly e ocupância ficam sem solução limpa.** Declarar, não esconder.
- **Pontos marcados [VERIFICAR]** não foram conferidos contra o Métodos; não afirmar na carta antes de checar.
- Esta versão da carta não deve citar nenhum número novo antes de sair da análise.
