# Consolidação (02/12/2026, parte 2) — manuscrito 2051827

Continuação de `CONSOLIDACAO_2026-12-02.md`. Cobre o que foi feito depois do pacote de MD: o teste 2.2,
os checklists, a aplicação das correções no manuscrito e o itálico nas espécies.

## 1. Entregas desta parte

| Arquivo | O que é |
|---|---|
| `correcao/2051827_Manuscript_R2_correcoes_em_vermelho.docx` | **O manuscrito corrigido.** 32 alterações em vermelho (texto novo) e vermelho tachado (texto removido); itálico das espécies aplicado sem vermelho; Figuras 5 e 8 trocadas |
| `correcao/Checklist_Revisores_Eulalio_FINAL.docx` | Checklist em inglês: 20 itens, pergunta literal, resposta proposta, tarefas, tabela de auditoria |
| `correcao/Checklist_Revisores_Eulalio_PT_FINAL.docx` | O mesmo em português (a carta tem de ir em inglês; esta versão é para leitura) |
| `correcao/CORRECOES_MANUSCRITO_E_CARTA.md` | Documento-fonte das correções, seções 0–16 |
| `correcao/aplicar_correcoes_r2.py` | Reaplica as 32 correções em vermelho a partir do R1 |
| `correcao/corrigir_italicos_especies.py` | Reaplica o itálico das espécies e a troca das Figuras 5 e 8 |
| `correcao/gerar_checklist_revisores{,_pt}.py` | Regeram os dois checklists; editar o EN e rodar os dois |
| `data-sens-receptor-fixo/{results.json,summary.txt,manifest.json}` | Resultado do teste 2.2 |

## 2. Item 2.2 — teste com receptor fixo (concluído)

`scripts/sens_receptor_fixo.py`, rodado no servidor em 02/12. Mesmos 4 esqueletos, cadeia A fixa,
T = 0,1, ruído 0,05, sem C e X, **500 sequências por esqueleto contra 30 no conjunto original**
(diferença de delineamento que tem de ser declarada na carta); depois Boltz-2 com receptor nativo,
3 sementes × 5 amostras, no finalista e nas 10 melhores sequências novas de cada esqueleto.

| Finalista | Reaparece com receptor fixo? | Posição entre 11 (confiança / ipTM) | Melhor alternativa |
|---|---|---|---|
| NGGRPDAP (L) | 0 de 500 | 1º / 2º | GPGRSDSP 0,925 (abaixo) |
| GQNDS (L) | 0 de 500 | 1º / 1º | GSGSG 0,894 (abaixo) |
| GGHSE (M) | **241 de 500** | 3º / 5º | GGHSV 0,933 (**acima** de 0,902) |
| GGKPGEP (M) | 0 de 500 | 3º / 1º | GGKGGTP 0,930 (**acima** de 0,928) |

Jensen–Shannon médio por posição: 0,31 a 0,37. Leitura: o redesenho do receptor muda **quais
sequências são amostradas**, mas não o **nível** dos escores. Os finalistas não são artefato de
resíduos inexistentes no alvo, e também não são claramente os melhores. Viés a declarar: finalistas
escolhidos por escore alto do Boltz-2, alternativas escolhidas pelo escore do ProteinMPNN; e as
alternativas não passaram pelo critério anticlivagem.

## 3. O que entrou no manuscrito (tudo verificado)

Reenquadramento 1.1/2.1 (título, palavras-chave, resumo, introdução, conclusão); as três análises
novas (2.3a Boltz × cristal com a contaminação de treino declarada, 2.3b ipTM, 2.2 receptor fixo) em
Métodos 2.3/2.5, em três parágrafos novos na Seção 3.4, no resumo e na Discussão; 1.2a (glicina como
consequência do filtro), 1.2b (polyGly), 1.4 (Δ no posto médio da Fig. 6B), m3 (entropia nos
Métodos), m2 (N-terminal em pH 10 + referência Grimsley et al. 2009, doi 10.1002/pro.19), 1AVU × 1AVW,
cinco erros de digitação reais, um parágrafo de limitações antes do fecho da Discussão.

**Itálico das espécies (sem vermelho, pedido de 02/12):** 26 trechos no texto; os 82 binômios do
documento conferidos em itálico, inclusive em tabelas, legendas e referências; ordem e família
(Lepidoptera, Noctuidae) mantidas em redondo. Figuras 5 e 8 regeradas com a espécie em itálico
(`italic_species()` novo em `manuscript/figures/frontiers_style.py`, usado em `make_figures_final.py`
e `make_figures_e2_md.py`) e trocadas dentro do .docx; as imagens antigas eram byte a byte iguais às
submetidas, e o tamanho em pixels não mudou. Isso também fecha o item menor m1.

## 4. Auditoria — o que NÃO foi verificado

- 85,9% de glicina nas 147 cíclicas discordantes: só aparece na fala do revisor, não está no R1.
- Corte de treino do Boltz-2 (2023-06-01): fontes secundárias; o artigo original não foi consultado.
- Conteúdo dos 4 artigos do item 2.7: existem no Crossref, mas ninguém os leu. Rettie et al. 2025 já
  estava no manuscrito e também não foi conferido.
- Rótulos "0./0.4" cortados (Figs. 5 e 7) e o hífen no "ρ = -0.60" da Fig. 6A: vistos só nas imagens,
  não reproduzidos nos geradores.
- Ki de GORE1/GORE2 e o YAML dos outros 3 finalistas (só o do NGGRPDAP foi aberto).
- O visual dos .docx: nenhum foi aberto no Word nesta sessão.

## 5. O que falta

**Depende da MD de 500 ns (pacote pronto em `md_500ns_parceiro/`, testado com 1 ns):** itens 1.3, 1.5,
2.4, 2.5, 2.6 e a Figura 8 nova com estruturas representativas; reescrita das Seções 3.5–3.8 e do
resumo. Enviar o pacote ao parceiro, com o campo de força à parte.

**Decisões do usuário:** (a) item 1.4, corrigir o texto ou refazer a Fig. 6B sem o Δ; (b) N-terminal
neutro ou carregado nos 500 ns; (c) incluir controles embaralhados e GORE1/GORE2 no pacote;
(d) manter ou reverter o itálico nos títulos das referências.

**Antes de submeter:** criar as Tabelas Suplementares SX (Boltz × cristal), SY (ipTM) e SZ (receptor
fixo), que já estão citadas no texto; ler os artigos do 2.7 e inserir as referências; rodar o
cruzamento citações × referências; regerar as Figuras 5 e 7 sem rótulos cortados.

## 6. Git e servidor

Tudo commitado e **pushado**: `8c4b121` → `5175e26` (16 commits). Servidor em `~/design-inibidores`
atualizado para `5175e26`; as cópias feitas por scp que travavam o merge foram para
`/tmp/scp_backup_dez02/` e conferidas, idênticas ao que veio do git (a única diferença era a correção
do docstring de `sens_receptor_fixo.py`, que o git trouxe certa). Nada rodando na GPU.

Restos no servidor: `~/md_teste_parceiro/`, `/tmp/scp_backup_boltz/`, `/tmp/scp_backup_dez02/`,
`/tmp/nvinst`. Só no servidor: `data-boltz-vs-crystal/boltz_out/` (105 modelos) e
`data-sens-receptor-fixo/boltz_out/` (3 sementes × 220 predições). Driver NVIDIA instalado pelo `.run`:
reinstalar depois de atualizar o kernel. A senha sudo foi digitada no chat em sessão anterior;
não está em arquivo nem em memória, e vale trocá-la.

Arquivos antigos a apagar quando o Word estiver fechado: `correcao/Checklist_Revisores_Eulalio.docx`,
`..._PT.docx`, `..._atualizado.docx`, `..._PT_atualizado.docx` (substituídos pelos `_FINAL`).
