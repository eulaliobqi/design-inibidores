"""
gerar_checklist_revisores.py -- gera correcao/Checklist_Revisores_Eulalio.docx: para cada questionamento dos revisores
(texto literal de `Revisões Artigo - Eulálio.docx`), a resposta proposta para a carta e as tarefas como lista de verificação.
Estado das caixas = o que foi VERIFICADO em 02/12/2026 (R1 = 2051827_Manuscript - R1.docx e .odt de 02/11).
Respostas escritas para valer DEPOIS que a alteração correspondente for aplicada no manuscrito.
Uso: python correcao/gerar_checklist_revisores.py
"""
import re, zipfile, html
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = Path(__file__).parent
x = zipfile.ZipFile(ROOT / "Revisões Artigo - Eulálio.docx").read("word/document.xml").decode("utf8")
x = re.sub(r"</w:p>", "\n", x); x = re.sub(r"<[^>]+>", "", x)
REV = html.unescape(x)
r1 = REV[REV.index("This computational study"):REV.index("Reviewer 2")]
r2 = REV[REV.index("The manuscript presents"):]


def cut(txt, a, b, incl=True):
    i = txt.index(a); j = txt.index(b, i) + (len(b) if incl else 0)
    return txt[i:j].strip()


Q = {
 "R1.1": cut(r1, "Without inhibition", "prioritization study."),
 "R1.2a": cut(r1, "Explain how banning", "cyclic set),"),
 "R1.2b": cut(r1, "address polyglycine", "scrambled controls,"),
 "R1.2c": cut(r1, "and account for conformational", "entropy costs."),
 "R1.3": cut(r1, "Single 10 ns runs", "near-attack frames cautious."),
 "R1.4": cut(r1, "Reconcile Section 2.5", "in ranking);"),
 "R1.5": "add more scrambled decoys where possible;",
 "R1.6": cut(r1, "clarify distinct sequence counts", "527/543);"),
 "R1.7": cut(r1, "fix typos/signs", "Figures 5 and 7)."),
 "R2.1": cut(r2, "1. The relationship", "introduction accordingly."),
 "R2.2": cut(r2, "2. In Section 2.3", "kept fixed."),
 "R2.3a": cut(r2, "3. Since experimental", "binding modes."),
 "R2.3b": cut(r2, "Moreover, considering", "designed peptides."),
 "R2.4": cut(r2, "4. My main concern", "Boltz-2 predictions."),
 "R2.5": cut(r2, "5. MM-GBSA", "described in greater detail."),
 "R2.6": cut(r2, "6. Most of the natural", "methodology."),
 "R2.7": cut(r2, "7. The Discussion", "present work."),
 "m1": "1. In Figure 8, the scientific names of the species should be italicized.",
 "m2": "2. The protonation of the amino termini of linear peptides at pH 10.0 should be justified.",
 "m3": cut(r2, "3. The omission of entropic", "linear and cyclic peptides."),
}
D, P, N = "☑", "◐", "☐"   # feito / parcial / pendente
# cada item: (titulo, estado, resposta EN, [(caixa, tarefa)], evidencia)
I = [
 ("R1.1", "Chamar de 'inibidores' sem ensaio; reenquadrar", N,
  "We agree. The manuscript is now framed as a computational prioritization study. The title is 'Structure-guided de novo design of candidate peptides targeting digestive trypsins of lepidopteran pests: a computational prioritization study'; 'proteolytic stability' was removed from the keywords; and the abstract, introduction, discussion and conclusion now use 'inhibitor' only for the natural inhibitors and 'candidate peptides' for the designed sequences. The abstract states that no inhibitory activity or proteolytic stability was measured. Enzymatic inhibition and cleavage assays are the next step and lie outside the scope of this computational work.",
  [(N, "Trocar o título"), (N, "Keywords: 'proteolytic stability' -> 'cleavage-resistance motifs'; incluir 'computational prioritization'"),
   (N, "Abstract: frase final 'no inhibitory activity or proteolytic stability was measured'"), (N, "Trocar 'peptide inhibitors' por 'candidate peptides' nos 8 trechos listados (§1 do documento de correções)"),
   (D, "Resumo já diz 'peptide candidates' e 'experimental validation is needed' (R1)")],
  "correcao/CORRECOES_MANUSCRITO_E_CARTA.md §1. R1: 'inhibitor' 93x; 'proteolytic stability' 6x; título e keywords iguais no .odt."),
 ("R1.2a", "Banir KRFYWLMAV remove âncoras P1 e enriquece Gly", P,
  "The cleavage-resistance criterion removes K and R (trypsin P1), F, Y, W, L and M (chymotrypsin and elastase-2) and A and V (elastase-1). It therefore excludes by construction the canonical P1 residues of trypsin inhibitors, and the surviving set is enriched in glycine (49.4% of residues in the L track) and nearly devoid of K/R (0.22%, always followed by proline). This is a direct consequence of the criterion and an explicit trade-off between canonical P1-S1 recognition and predicted resistance to cleavage, not an independent finding. GGKPGEP, the only finalist with a basic residue, is the case that tests this trade-off. We added this to the Discussion.",
  [(D, "Números já no texto: K/R 4,3% das sequências resistentes; 0,22% dos resíduos; Gly 49,4% (Seção 3.3)"), (N, "Colar o parágrafo da Discussão (§2 do documento de correções)"),
   (N, "Conferir o 85,9% de Gly do conjunto cíclico discordante citado pelo revisor (não achei no R1)")],
  "R1 Seção 2.4 (critério) e 3.3. O 85,9% não aparece no texto do R1."),
 ("R1.2b", "PolyGly sem controle embaralhado válido", P,
  "Polyglycine candidates (two linear and one cyclic among the 80 per track) cannot be scrambled, so their paired difference is undefined; we state this explicitly and note that none of the four final candidates is a polyglycine sequence. We also note that, for these sequences, a positive paired difference cannot be interpreted.",
  [(D, "Texto já admite os 3 polyGly sem embaralhado"), (N, "Acrescentar 'none of the four finalists is polyglycine' (conferido: NGGRPDAP, GQNDS, GGHSE, GGKPGEP)"),
   (N, "Opcional: controle alternativo (um Gly trocado por resíduo permitido) para os polyGly; se não for feito, declarar limitação")],
  "R1 Seção 3.4."),
 ("R1.2c", "Custo de entropia conformacional", N,
  "We now state in Methods 2.6 that MM-GBSA and PRODIGY values do not include the conformational entropy of the peptide, and we discuss the consequence for the comparison between flexible linear and cyclic peptides. The 500 ns simulations additionally allow flexibility to be estimated (RMSF, number of conformational clusters) as a qualitative proxy. [fill after the MD]",
  [(D, "Discussão já tem o parágrafo sobre entropia (Genheden e Ryde 2015; Drake e Pettitt 2018; Wand e Sharp 2018)"), (N, "Frase nos Métodos 2.6 (ver m3)"), (N, "RMSF e nº de clusters dos 500 ns (depende da MD)")],
  "Mesma frase do m3."),
 ("R1.3", "Dependência da distância inicial; réplicas e trajetórias longas", N,
  "[to be completed after the simulations] We ran three independent 500 ns replicas for each of the four candidates. We report, per replica, whether the peptide remains in or enters S1, its residence time, and whether the result depends on the starting pose. Statements on pH robustness, K/R-Pro versus Gly-K/R register shifts and near-attack conformations were kept cautious and are limited to what the replicas support.",
  [(D, "Pacote da MD pronto: 4 peptídeos x 3 sementes x 500 ns (md_500ns_parceiro_20261202.tar.gz)"), (N, "Enviar ao parceiro e conseguir o campo de força"), (N, "Pedir um teste de 5 ns para medir a velocidade na máquina dele"),
   (N, "Rodar as 12 simulações"), (N, "Análise de ocupância de S1, tempo de residência e dependência da pose inicial"), (N, "Reescrever Seções 3.5-3.8 e abstract com os números novos")],
  "md_500ns_parceiro/ (testado com 1 ns no servidor; retomada por checkpoint e JOBS>1 não testados)."),
 ("R1.4", "Seção 2.5 (Δ não usado) contra Seção 3.6 / Fig. 6B (Δ no ranking)", N,
  "We thank the reviewer. The paired difference was not used to select the candidates for molecular dynamics, but it was included as one of six columns in the descriptive mean rank of Figure 6B. We have clarified this in Section 2.5 and in the legend of Figure 6B. [Alternative: Figure 6B was redrawn without the paired-difference column.]",
  [(D, "Inconsistência confirmada: posto médio do NGGRPDAP (L) = (2+13+2+10+10+3)/6 = 6,7 inclui o Δ"), (N, "Escolher a saída A (texto) ou B (refazer a Fig. 6B sem o Δ)"),
   (N, "Aplicar a frase na Seção 2.5 e na legenda da Fig. 6B")],
  "CORRECOES §5."),
 ("R1.5", "Mais controles embaralhados", N,
  "[to be completed] For the four final candidates we ran additional scrambled controls in the 500 ns simulations, with the same protocol (N per candidate). For the screening stage, three scrambled controls per candidate were already used.",
  [(N, "Decidir quantos embaralhados por finalista (ideal 3; mínimo 1) e gerar as estruturas de partida"), (N, "Incluir em inputs/ e jobs.txt do pacote (hoje não estão)"), (N, "Rodar e analisar")],
  "Plano seção 0. Hoje o pacote só tem os 4 finalistas."),
 ("R1.6", "445/461 contra 527/543", P,
  "The counts 527 (L) and 543 (M) are sequence-target pairs, because sequences were deduplicated within, not across, species; they correspond to 445 and 461 distinct sequences. We now use 'sequence-target pairs' wherever 527 and 543 appear and state the correspondence in the legend of Figure 3.",
  [(D, "Seção 3.3 já explica pares sequência-alvo e 445/461 distintas"), (N, "Usar 'sequence-target pairs' no abstract, Fig. 3 e Tabela"), (N, "Repetir a correspondência na legenda da Fig. 3")],
  "R1 Seção 3.3; .odt traz também 'nested rather than a partition' nos Métodos."),
 ("R1.7", "12,2 contra -12,2; rótulos '0./0.4' cortados nas Figs. 5 e 7", N,
  "[confirm after the search for unsigned values] We checked all values and signs: binding free energies are reported as negative numbers throughout (the most negative value in the pH 8.2 set is -12.2 kcal/mol). Figures 5-7 were regenerated with fixed-format tick labels and without clipped legends.",
  [(D, "Texto: só '-12,2' (2 ocorrências, ambas com sinal)"), (N, "Procurar '12,2' sem sinal em tabelas e material suplementar"), (N, "Fig. 5C: legenda 'passes/fails' cortada"), (N, "Fig. 7A: rótulos NGGRPDAP/GGKPGEP sobrepostos"),
   (N, "Fig. 6A: 'ρ = -0.60' com hífen (usar o sinal de menos)"), (N, "Não reproduzi os rótulos '0./0.4'; refazer com formato fixo de casas decimais")],
  "Figuras vistas nas imagens do R1."),
 ("R2.1", "Papel dos inibidores naturais pouco claro", N,
  "We agree and have clarified this. Natural inhibitors are used in two ways only: as the source of the catalytic subsites transferred to the target proteases and as positive controls for score calibration. Their scaffolds were not used to build the peptides, which were generated de novo with RFdiffusion and ProteinMPNN. We added this statement to the abstract and the introduction and revised the title (see R1.1).",
  [(N, "Frase no abstract (Methods)"), (N, "Parágrafo na introdução antes de 'Here, we hypothesize...'"), (N, "Título (junto com R1.1)")],
  "CORRECOES §1."),
 ("R2.2", "Por que o receptor foi redesenhado no ProteinMPNN", P,
  "In the generative step ProteinMPNN was run on the RFdiffusion complex without fixing the receptor chain, so both chains were redesigned and only the peptide chain was retained. All candidates were then re-folded with Boltz-2 using the native receptor sequence, so the receptor redesign does not enter the reported scores. As a sensitivity test we repeated the sequence design with the receptor fixed on the four final backbones (500 sequences per backbone, versus 30 in the original run). With the receptor fixed, ProteinMPNN did not regenerate three of the four final peptides (NGGRPDAP, GQNDS and GGKPGEP were absent from all 500 samples) and regenerated GGHSE in 241 of 500; position-wise amino-acid distributions differed (mean Jensen-Shannon distance 0.31-0.37). We re-folded with Boltz-2, using the native receptor, each final peptide and the ten best new sequences of its backbone. The final peptides ranked 1st, 1st, 3rd and 3rd of 11 by confidence (NGGRPDAP, GQNDS, GGHSE, GGKPGEP) and 2nd, 1st, 5th and 1st by ipTM. Alternatives designed with the fixed receptor scored comparably, and for two backbones (GGHSE, GGKPGEP) some scored higher than the final peptide. Because the final peptides were originally selected for high Boltz-2 scores whereas the new sequences were chosen by ProteinMPNN score, this comparison favours the final peptides, and the new sequences were not filtered by the cleavage criterion. We conclude that redesigning the receptor changed which sequences were sampled but not the level of Boltz-2 scores: the final peptides do not appear to be artefacts of receptor residues absent from the targets, but they are also not uniquely best.",
  [(D, "Confirmado: FASTA original 'fixed_chains=[], designed_chains=[A,B]'; YAML do Boltz-2 com receptor nativo (conferido só no NGGRPDAP)"), (D, "Teste com receptor fixo rodado (cabeçalho novo: fixed_chains=['A']); atenção: 500 sequências no novo contra 30 no original"),
   (D, "Resultados do Boltz-2 prontos (data-sens-receptor-fixo/; 4 esqueletos x 11 sequencias x 15 predições)"), (N, "Conferir o YAML dos outros 3 finalistas"), (N, "Frase nos Métodos 2.3 (onde está o ProteinMPNN) e tabela suplementar SZ")],
  "scripts/sens_receptor_fixo.py; data-sens-receptor-fixo/ (resultados no repositório); CORRECOES §9."),
 ("R2.3a", "O Boltz-2 reproduz os modos de ligação experimentais?", P,
  "Four of the seven complexes tested (2PTC, 1SFI, 1AVW, 1TAB) were released before the Boltz-2 training cutoff and are therefore likely part of its training data; three were reproduced (DockQ 0.94-0.98), which shows recall of known binding modes, while 1TAB was not (DockQ 0.05). On three complexes released afterwards, the top-ranked model was of medium quality for two (8UO7, 8WK1; DockQ 0.65 and 0.67) and incorrect for one (9CT1; DockQ 0.05), although a correct pose was present among its 15 models (best DockQ 0.90). We therefore treat Boltz-2 poses as hypotheses to be tested by molecular dynamics (Supplementary Table SX).",
  [(D, "Análise feita: 7 complexos x 15 modelos (data-boltz-vs-crystal/results.csv)"), (N, "Tabela suplementar SX"), (N, "Verificar o corte de treino no artigo do Boltz-2 (2023-06-01 vem de fontes secundárias)"),
   (N, "Trocar 1AVU por 1AVW na análise de pose (1AVU = inibidor livre)"), (N, "Investigar o P1 'n/d' do 8WK1 e 9CT1"), (N, "Colar o texto nos Métodos e na Discussão")],
  "correcao/RESPOSTA_2.3a_Boltz_vs_cristal.md."),
 ("R2.3b", "Por que confidence score e não ipTM", P,
  "The confidence score is 0.8 x complex pLDDT + 0.2 x ipTM (verified in our outputs), so it is dominated by the receptor, which is much larger than the peptide. We therefore re-ranked all candidates by ipTM using the existing predictions (Supplementary Table SY). The two scores are correlated (median across the 16 species-track combinations of the per-combination Spearman: 0.87 over all resistant candidates; 0.69 among the top ten per species) but select the same top candidate in few cases (top-1 identical in 1 of 16 species-track combinations at the screening stage and 7 of 16 among the top ten). The four final candidates remain within the top five by ipTM in the tracks where they were selected. The sign of the paired difference agreed in 87% of candidates (136 of 157). In the crystal benchmark (7 complexes) the model with the highest ipTM was better than the highest-confidence model in two cases (1TAB, DockQ 0.05 to 0.53, acceptable; 9CT1, 0.05 to 0.87, high), similar in four (differences of 0.02 or less) and worse in one (8UO7, 0.65 to 0.54), so ipTM is not uniformly superior and n is small. We keep the original ranking and report both metrics.",
  [(D, "Reranking feito (scripts/rerank_iptm.py; correcao/ranking_iptm/)"), (D, "ipTM 10/10 na calibração conferido na Tabela 2 (margem mínima 0,005, SKTI com S. frugiperda)"),
   (D, "Números recalculados a partir de outputs/rerank_iptm/summary.txt (medianas, 1/16 e 7/16, 157, 136, 123 contra 108) e de results.csv (DockQ por critério)"), (N, "Não citar a sobreposição top-10 da E2 (10/10 por construção)"), (N, "Tabela suplementar SY (usar os CSV)"), (N, "Decisão tomada: ranking do manuscrito não muda; ipTM como análise de sensibilidade")],
  "correcao/RESPOSTA_2.3b_ipTM.md; correcao/ranking_iptm/."),
 ("R2.4", "MD de 10 ns insuficiente; replicatas, convergência, H-bonds, contatos, clusters, estruturas representativas", N,
  "[to be completed after the simulations] We performed three independent 500 ns replicas for each of the four candidates and report: peptide and complex RMSD, anchor-Asp189 distance, S1 occupancy per block, convergence (block analysis and between-replica differences), hydrogen-bond occupancies, residue-level contact maps, and conformational clustering. Figure 8 now shows the representative structures of the main clusters; the initial Boltz-2 poses are shown as a secondary panel.",
  [(D, "Pacote da MD pronto"), (N, "Rodar as 12 simulações (parceiro)"), (N, "scripts/postprocess_pbc.sh antes de qualquer RMSD"), (N, "Pacote de análise: RMSD, S1 por bloco, convergência, H-bonds, contatos, clusters, RMSF"),
   (N, "Fig. 8 nova com estruturas representativas (itálico nas espécies, ver m1)")],
  "md_500ns_parceiro/README.md."),
 ("R2.5", "MM-GBSA no ranking, 2 ns de calibração", N,
  "[to be completed after the simulations] We recalculated MM-GBSA on the last blocks of each 500 ns replica and report convergence and between-replica variability; the generalized-Born model, ionic strength, dielectric constants, number of frames and interval are now described in Methods. Because MM-GBSA favoured the natural inhibitors in only 4 of 10 comparisons and tracks interface size (Spearman rho = -0.93), its weight in the aggregate ranking was reduced [or: it is reported but excluded from the aggregate score].",
  [(N, "Rodar gmx_MMPBSA nos 500 ns (trjconv -pbc mol -center antes; python 3.11)"), (N, "Decidir: reduzir o peso ou tirar o MM-GBSA do escore agregado"), (N, "Descrever os parâmetros nos Métodos"), (N, "Refazer a Fig. 6B se o escore mudar")],
  "Regras do projeto para gmx_MMPBSA."),
 ("R2.6", "Por que GORE1 e GORE2 não entraram como controles positivos", N,
  "[to be completed] GORE1 and GORE2 were added as positive controls and run with the same protocol against A. gemmatalis and S. frugiperda. If the pipeline does not recover them, we report this as a limitation. Note that measured Ki values are species-specific (A. gemmatalis: 0.49 and 0.10 mM; S. frugiperda: 1.41 and 0.49 mM) and are not interchangeable.",
  [(N, "Obter/gerar as estruturas de partida de GORE1 e GORE2 (Boltz-2) para as 2 espécies"), (N, "Incluir no pacote da MD e rodar"), (N, "Conferir os Ki no corpus antes de citar (memória do projeto: 0,49/0,10 mM A. gemmatalis; 1,41/0,49 S. frugiperda)")],
  "Plano seção 0; GORE não está no pacote."),
 ("R2.7", "Comparar com estudos de design de novo de peptídeos inibidores", N,
  "We added a paragraph to the Discussion comparing our approach with recent de novo binder and macrocycle design studies that include experimental validation (Cao et al., 2022; Bennett et al., 2023; Bhardwaj et al., 2022; Pacesa et al., 2025; Rettie et al., 2025). Those studies measured binding experimentally, whereas ours does not; targets and binder sizes also differ, so their success rates cannot be transferred to our candidates. [Adjust after reading the papers.]",
  [(D, "4 referências verificadas no Crossref (existem, com DOI e metadados); Rettie 2025 já está no manuscrito e não foi checada por mim"), (N, "Ler os 4 artigos e confirmar o que cada um validou experimentalmente"), (N, "Buscar estudos mais próximos (peptídeos desenhados contra proteases, com Ki)"),
   (N, "Escrever o parágrafo e inserir as referências; rodar o cruzamento citações x referências")],
  "CORRECOES §12. Cao 10.1038/s41586-022-04654-9; Bennett 10.1038/s41467-023-38328-5; Bhardwaj 10.1016/j.cell.2022.07.019; Pacesa 10.1038/s41586-025-09429-6."),
 ("m1", "Itálico nas espécies da Fig. 8", N,
  "Done: species names are italicized in the titles and legend of Figure 8 (redrawn with representative structures, see R2.4).",
  [(D, "Confirmado que estão sem itálico no R1"), (N, "Refazer a Fig. 8 com itálico nos títulos e na legenda")], "Fig. 8 do R1."),
 ("m2", "Justificar a protonação do N-terminal dos lineares em pH 10", N,
  "Linear peptides were simulated with charged termini (NH3+ and COO-) at both pH values. At pH 10.0 the alpha-amino group (mean pKa of about 7.7 in folded proteins; Grimsley et al., 2009) would be predominantly neutral, so the charged N-terminus is a limitation of the 10 ns simulations of linear peptides at that pH. In the 500 ns simulations the N-terminus was set to its neutral form at pH 10.0.",
  [(D, "Conferido nos build_report.json: nenhum linear de 10 ns teve N-terminal neutro; Seção 2.6 diz NH3+ nos dois pH"), (N, "Decisão sua: manter N-terminal neutro nos 500 ns (responde ao revisor, quebra a comparação com 10 ns) ou usar carregado"),
   (N, "Inserir Grimsley, Scholtz e Pace 2009 (doi 10.1002/pro.19, verificado) e a frase nos Métodos 2.6")],
  "CORRECOES §14. O R1 não cita Grimsley."),
 ("m3", "Declarar a omissão de entropia no MM-GBSA nos Métodos", N,
  "We now state in Methods 2.6 that MM-GBSA and PRODIGY free energies do not include the conformational entropy of the peptide, which may bias the comparison between flexible linear and cyclic peptides; the values are used as relative descriptors only.",
  [(D, "Confirmado: a entropia só aparece na Discussão no R1"), (N, "Colar a frase nos Métodos 2.6")], "CORRECOES §4."),
]

AUD = [
 ("Escore de confiança = 0,8 x pLDDT + 0,2 x ipTM", "Recalculado em 2PTC no results.csv", "confirmado"),
 ("2.3a: DockQ do modelo de topo (0,98; 0,98; 0,94; 0,05; 0,65; 0,67; 0,05) e melhor do 9CT1 (0,90)", "Recalculado de data-boltz-vs-crystal/results.csv", "confirmado"),
 ("2.3b: medianas 0,87 e 0,69; top-1 igual 1/16 e 7/16; 157 candidatos; mesmo sinal 136 (87%); Δ>0 123 x 108", "Recalculado de outputs/rerank_iptm/summary.txt", "confirmado"),
 ("2.3b: frase 'ipTM acertou 1TAB e 9CT1'", "Com ipTM o 1TAB dá DockQ 0,53 (aceitável, não correto) e o 8UO7 piora (0,65 para 0,54); a frase omitia isso", "CORRIGIDO"),
 ("2.2: posições (1º/1º/3º/3º por confiança; 2º/1º/5º/1º por ipTM), 241/500, JS 0,31-0,37", "Recalculado de data-sens-receptor-fixo/summary.txt e results.json", "confirmado"),
 ("2.2: 500 sequências no teste contra 30 no original", "Contado nos arquivos; texto antigo dizia 'mesmos parâmetros'", "CORRIGIDO"),
 ("2.2: seção dos Métodos para a frase nova", "O ProteinMPNN está na Seção 2.3 do manuscrito (e não na 2.4)", "CORRIGIDO"),
 ("1.2a: Gly 49,4%; K/R 0,22% dos resíduos (sempre antes de Pro); K/R em 4,3% das sequências", "Conferido no texto do R1", "confirmado"),
 ("1.2a: 85,9% de Gly nas 147 cíclicas discordantes", "Só aparece na fala do revisor; não está no R1", "NÃO verificado"),
 ("1.2b: 2 lineares + 1 cíclico polyGly entre os 80 por frente", "Conferido no texto do R1 (Seção 3.4)", "confirmado"),
 ("1.4: posto médio do NGGRPDAP 6,7 inclui Δ", "Aritmética conferida; os seis postos vieram da Fig. 6B, não rederivados", "parcial"),
 ("1.7: sinal de -12,2; rótulos '0./0.4'; 'ρ = -0.60'", "-12,2 conferido no texto; rótulos e hífen só vistos nas imagens, não reproduzidos", "parcial"),
 ("Corte de treino do Boltz-2 (2023-06-01); conteúdo dos 4 artigos do 2.7; Ki de GORE1/2; YAML dos 3 outros finalistas", "Não conferidos em fonte primária", "NÃO verificado"),
]

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for a in ("left_margin", "right_margin"): setattr(sec, a, Cm(1.8))
sec.top_margin = sec.bottom_margin = Cm(1.6)
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), color); tcPr.append(s)


def widths(table, ws):
    table.autofit = False
    for row in table.rows:
        for c, w in zip(row.cells, ws): c.width = Cm(w)


def para(cell, text, bold=False, italic=False, size=None, color=None):
    p = cell.paragraphs[0] if not cell.paragraphs[0].text and len(cell.paragraphs) == 1 else cell.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    p.paragraph_format.space_after = Pt(2)
    return p


t = doc.add_paragraph(); r = t.add_run("Checklist de resposta aos revisores (versão final, auditada)"); r.bold = True; r.font.size = Pt(18)
doc.add_paragraph("Manuscrito Frontiers 2051827 (major revision). Perguntas dos revisores em texto literal; resposta proposta para a carta (EN); tarefas como lista de verificação.")
p = doc.add_paragraph()
p.add_run("Legenda das caixas: ").bold = True
p.add_run(f"{D} feito e verificado   {P} parcial   {N} pendente.  ")
p.add_run("Estado verificado em 02/12/2026 contra 2051827_Manuscript - R1.docx e contra o .odt de trabalho de 02/11 (nenhuma das duas já traz as respostas). ").italic = True
p = doc.add_paragraph()
p.add_run("Atenção: ").bold = True
p.add_run("as respostas estão redigidas para valer depois que a alteração correspondente for aplicada no manuscrito; os trechos entre [colchetes] dependem de resultados que ainda não existem (MD de 500 ns e resultado do teste 2.2). Nada aqui deve ir à carta antes disso.")

doc.add_heading("Auditoria (02/12/2026)", level=2)
ta = doc.add_table(rows=1, cols=3); ta.style = "Light Grid Accent 1"
for c, h in zip(ta.rows[0].cells, ["Afirmação", "Como foi checada", "Resultado"]):
    c.text = ""; para(c, h, bold=True, size=9)
for a_, b_, c_ in AUD:
    r_ = ta.add_row().cells
    for c, tx in zip(r_, (a_, b_, c_)):
        c.text = ""; para(c, tx, size=9, bold=(tx.isupper()))
widths(ta, [7.2, 7.2, 2.8])

doc.add_heading("Resumo", level=2)
tb = doc.add_table(rows=1, cols=4); tb.style = "Light Grid Accent 1"
for c, h in zip(tb.rows[0].cells, ["Item", "Questionamento", "Estado", "Depende de"]):
    c.text = ""; para(c, h, bold=True, size=9)
dep = {"R1.3": "MD", "R1.5": "MD", "R1.2c": "MD (parte)", "R2.4": "MD", "R2.5": "MD", "R2.6": "MD", "R2.2": "teste em andamento", "R1.4": "sua decisão", "m2": "sua decisão", "R2.7": "leitura dos artigos"}
for iid, title, state, *_ in I:
    row = tb.add_row().cells
    row[0].text = ""; para(row[0], iid, bold=True, size=9)
    row[1].text = ""; para(row[1], title, size=9)
    row[2].text = ""; para(row[2], state, size=11)
    row[3].text = ""; para(row[3], dep.get(iid, "texto/figura"), size=9)
widths(tb, [1.6, 9.2, 1.6, 4.8])

for iid, title, state, resp, tasks, ev in I:
    doc.add_paragraph()
    tb = doc.add_table(rows=5, cols=2); tb.style = "Table Grid"
    h = tb.rows[0].cells; m = h[0].merge(h[1]); m.text = ""
    para(m, f"{state}  {iid}: {title}", bold=True, size=11, color="FFFFFF"); shade(m, "1F4E79")
    rows = [("Revisor (literal)", Q[iid]), ("Resposta proposta (carta)", resp)]
    for k, (lab, txt) in enumerate(rows, start=1):
        a, b = tb.rows[k].cells; a.text = ""; b.text = ""
        para(a, lab, bold=True, size=9); shade(a, "DEEAF6")
        para(b, txt, italic=(k == 1), size=9.5)
    a, b = tb.rows[3].cells; a.text = ""; b.text = ""
    para(a, "Tarefas", bold=True, size=9); shade(a, "DEEAF6")
    for box, tx in tasks: para(b, f"{box}  {tx}", size=9.5)
    a, b = tb.rows[4].cells; a.text = ""; b.text = ""
    para(a, "Evidência / arquivo", bold=True, size=9); shade(a, "DEEAF6")
    para(b, ev, size=9)
    widths(tb, [3.2, 14.0])

out = ROOT / "Checklist_Revisores_Eulalio_FINAL.docx"
try:
    doc.save(out)
except PermissionError:   # arquivo aberto no Word: salva ao lado, sem forcar
    out = out.with_name(out.stem + "_atualizado.docx"); doc.save(out)
print("ok", out, len(I), "itens")
