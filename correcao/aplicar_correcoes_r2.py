"""
aplicar_correcoes_r2.py -- aplica no manuscrito R1 as correcoes aos revisores, em VERMELHO
(texto novo em vermelho; texto removido em vermelho tachado), gerando
`2051827_Manuscript_R2_correcoes_em_vermelho.docx`. Nao altera o arquivo original.

Escopo: so o que esta VERIFICADO em 02/12/2026 (itens 1.1, 1.2a, 1.2b, 1.2c/m3, 1.4, 1.6, 1.7 parcial,
2.1, 2.2, 2.3a, 2.3b, m2) + as tres analises novas (Boltz vs cristal, reranking por ipTM, receptor fixo).
Itens que dependem da MD de 500 ns (1.3, 1.5, 2.4, 2.5, 2.6, Fig. 8 nova) NAO foram escritos como feitos.
Prosa das insercoes revisada com as regras do humanizer (sem "crucial/notably/it is worth noting",
sem travessao decorativo, sem triade retorica, sem enfase promocional).

Uso: python correcao/aplicar_correcoes_r2.py
"""
import copy
from pathlib import Path
from docx import Document
from docx.shared import RGBColor
from docx.oxml.ns import qn
from docx.text.run import Run
from docx.text.paragraph import Paragraph

ROOT = Path(__file__).parent
SRC = ROOT / "2051827_Manuscript - R1.docx"
OUT = ROOT / "2051827_Manuscript_R2_correcoes_em_vermelho.docx"
RED = RGBColor(0xFF, 0x00, 0x00)
log = []


def _clone_empty(src_r):
    """Copia um run so com sua formatacao (rPr), sem texto."""
    new_r = copy.deepcopy(src_r)
    for child in list(new_r):
        if child.tag != qn("w:rPr"):
            new_r.remove(child)
    return new_r


def _mk(after_el, src_run, text, strike=False):
    new_r = _clone_empty(src_run._r)
    after_el.addnext(new_r)
    run = Run(new_r, src_run._parent)
    run.text = text
    run.font.color.rgb = RED
    if strike:
        run.font.strike = True
    return run


def sub(p, old, new, strike=True, tag=""):
    """Troca `old` por `new` dentro do paragrafo, atravessando runs. Mantem a formatacao local."""
    runs = list(p.runs)
    full = "".join(r.text for r in runs)
    if full.count(old) != 1:
        raise SystemExit("ERRO [%s]: %d ocorrencias de %r" % (tag, full.count(old), old[:60]))
    i = full.index(old)
    j = i + len(old)
    pos = 0
    first = None
    suffix = ""
    for r in runs:
        s, e = pos, pos + len(r.text)
        pos = e
        if e <= i or s >= j:
            continue
        a, b = max(i, s) - s, min(j, e) - s
        if first is None:
            first = r
            suffix = r.text[b:]
            r.text = r.text[:a]
        else:
            r.text = r.text[:a] + r.text[b:]
    anchor = first._r
    if strike and old.strip():
        anchor = _mk(anchor, first, old, strike=True)._r
    if new:
        anchor = _mk(anchor, first, new)._r
    if suffix:
        tail = _clone_empty(first._r)
        anchor.addnext(tail)
        Run(tail, first._parent).text = suffix
    log.append(("substituicao", tag or old[:45]))


def append(p, text, tag=""):
    """Acrescenta texto vermelho ao fim do paragrafo, com a formatacao do ultimo run."""
    last = p.runs[-1]
    _mk(last._r, last, (" " if not last.text.endswith(" ") else "") + text)
    log.append(("acrescimo", tag or text[:45]))


def para_after(p, text, tag=""):
    """Insere um paragrafo novo (vermelho) logo depois de p, com o mesmo estilo."""
    new_p = copy.deepcopy(p._p)
    for child in list(new_p):
        if child.tag != qn("w:pPr"):
            new_p.remove(child)
    p._p.addnext(new_p)
    np = Paragraph(new_p, p._parent)
    src = p.runs[0]
    r_el = _clone_empty(src._r)
    new_p.append(r_el)
    run = Run(r_el, np)
    run.text = text
    run.font.color.rgb = RED
    run.font.strike = False
    log.append(("paragrafo novo", tag or text[:45]))
    return np


d = Document(SRC)
P = d.paragraphs

# ---------------------------------------------------------------- 1.1 / 2.1 titulo e palavras-chave
sub(P[0], "From Natural Protease Inhibitors to De Novo Peptide Inhibitors Targeting Digestive Trypsins of Lepidopteran Pests",
    "Structure-Guided De Novo Design of Candidate Peptides Targeting Digestive Trypsins of Lepidopteran Pests: "
    "A Computational Prioritization Study", tag="titulo (1.1, 2.1)")
sub(P[7], "proteolytic stability", "cleavage-resistance motifs", tag="keywords: tira 'proteolytic stability'")
sub(P[7], "crop protection.", "crop protection; computational prioritization.", strike=False, tag="keywords: acrescenta")

# ---------------------------------------------------------------- abstract
sub(P[10], "Linear and head-to-tail cyclic peptides were evaluated for predicted proteolytic susceptibility, "
           "structural compatibility, and active-site interaction persistence.",
    "Linear and head-to-tail cyclic peptides were evaluated for predicted proteolytic susceptibility, "
    "structural compatibility, and active-site interaction persistence. Co-folded poses were compared with seven "
    "crystallographic trypsin-inhibitor complexes, candidates were re-ranked by ipTM, and sequence design was "
    "repeated with the receptor held fixed.", strike=False, tag="abstract Methods: 3 analises novas")
sub(P[11], "Molecular dynamics showed that S1 occupancy strongly depended on the initial binding geometry.",
    "Molecular dynamics showed that S1 occupancy strongly depended on the initial binding geometry. "
    "Boltz-2 reproduced the crystallographic interface in three of the four complexes released before its training "
    "cutoff (DockQ 0.94-0.98), whereas on the three complexes released afterwards the top-ranked model reached DockQ "
    "0.65, 0.67 and 0.05. Ranking by ipTM instead of the confidence score changed the leading candidate in 15 of 16 "
    "species-track combinations, although the four shortlisted peptides stayed within the top five. Holding the "
    "receptor fixed during sequence design regenerated only one of the four shortlisted peptides.",
    strike=False, tag="abstract Results: 2.3a, 2.3b, 2.2")
append(P[12], "No inhibitory activity and no proteolytic stability were measured here, so the four peptides are "
              "prioritized hypotheses rather than established inhibitors.", tag="abstract Discussion: sem ensaio (1.1)")

# ---------------------------------------------------------------- introducao
sub(P[20], "(Passaro et al., 2025), Yet applying", "(Passaro et al., 2025). Yet applying", strike=False,
    tag="1.7 typo: virgula por ponto")
sub(P[20], "In particular, it remains unclear whether confidence scores from co-folding models can reliably "
           "prioritize short inhibitory peptides in this molecular context.",
    "In particular, it remains unclear whether confidence scores from co-folding models can reliably prioritize short "
    "inhibitory peptides in this molecular context. Both questions can be put to the model directly: whether it places "
    "a known inhibitor where crystallography places it, and whether the confidence score is the right quantity to rank "
    "by when the receptor contributes most of the residues.", strike=False, tag="intro: motiva 2.3a e 2.3b")
sub(P[21], "To investigate this hypothesis, we developed a structure-guided computational framework calibrated "
           "against natural protease inhibitors and composition-matched scrambled controls (Figure 1).",
    "Natural inhibitors enter the work in two ways and no others: they supply the catalytic subsites transferred to "
    "the target proteases, and they act as positive controls for score calibration. The peptides themselves were built "
    "de novo and derive from no natural scaffold. To investigate this hypothesis, we developed a structure-guided "
    "computational framework calibrated against natural protease inhibitors and composition-matched scrambled controls "
    "(Figure 1).", strike=False, tag="2.1: papel dos inibidores naturais")

# ---------------------------------------------------------------- metodos
sub(P[28], "(SKTI, 1AVU; (Song and Suh, 1998)", "(SKTI, 1AVU; Song and Suh, 1998)", strike=False, tag="1.7 typo SKTI")
sub(P[28], "(BBI, 1BBI; (Werner and Wemmer, 1992)", "(BBI, 1BBI; Werner and Wemmer, 1992)", strike=False, tag="1.7 typo BBI")
sub(P[28], "(EcTI, 4J2K; (Zhou et al., 2013)", "(EcTI, 4J2K; Zhou et al., 2013)", strike=False, tag="1.7 typo EcTI")
append(P[28], "Calibration uses sequences only. For the pose comparison described in Section 2.5 we used 1AVW, the "
              "complex of the same Kunitz inhibitor with porcine trypsin, because 1AVU contains the free inhibitor, and "
              "1TAB rather than 1BBI, which is an NMR structure of the free inhibitor.", tag="2.3a: 1AVU x 1AVW")

sub(P[30], "ProteinMPNN (Dauparas et al., 2022)  was run with default chain settings, allowing the receptor to be "
           "redesigned; only the peptide sequences were retained.",
    "ProteinMPNN (Dauparas et al., 2022) was run with default chain settings, which left both chains free to be "
    "redesigned; only the peptide sequences were retained. Every candidate was then co-folded with the native receptor "
    "sequence, so redesigned receptor residues enter none of the scores reported here. To measure what that choice "
    "costs, we repeated the sequence design on the four shortlisted backbones with the receptor chain held fixed, "
    "sampling 500 sequences per backbone against 30 in the original run, and re-folded each shortlisted peptide "
    "together with the ten best new sequences of its backbone (Supplementary Table SZ).", tag="2.2: receptor redesenhado")

append(P[32], "This rule removes the residues that trypsin itself prefers at P1, so it excludes canonical P1-S1 anchors "
              "by construction. What survives, and what that costs in recognition, is taken up in Sections 3.3 and 4.",
       tag="1.2a: criterio exclui ancoras P1")

sub(P[34], "The Δ score was not used as a selection criterion.",
    "The Δ score was not used as a selection criterion, although it is one of the six columns of the descriptive mean "
    "rank shown in Figure 6B.", strike=False, tag="1.4: Delta entra no posto medio")
append(P[34], "Two further analyses test how far the ranking depends on the metric and on the model. First, we scored "
              "every candidate again with ipTM alone, reusing the predictions already computed: the confidence score is "
              "0.8 x complex pLDDT + 0.2 x ipTM and is therefore dominated by the receptor, which is far larger than the "
              "peptide. Second, we predicted seven crystallographic trypsin-inhibitor complexes from sequence alone, "
              "under the same protocol, and compared the top-ranked model with the deposited structure using CAPRI "
              "criteria (fnat, ligand RMSD, interface RMSD and DockQ). Four of these complexes (2PTC, 1SFI, 1AVW and "
              "1TAB) were released before the Boltz-2 training cutoff and three (8UO7, 8WK1 and 9CT1) after it.",
       tag="2.3a + 2.3b: metodos")

sub(P[36], "Linear peptides had NH₃⁺ and COO⁻ termini at both pH values, whereas peptides in the M track had no free "
           "termini.",
    "Linear peptides had NH₃⁺ and COO⁻ termini at both pH values, whereas peptides in the M track had no free termini. "
    "The α-amino group has a mean pKa near 7.7 in folded proteins (Grimsley et al., 2009), so at pH 10.0 it would be "
    "largely neutral; the charged N-terminus is therefore a limitation of the linear-peptide runs at that pH. We kept it "
    "at both pH values so that the two conditions differ only in the protonation states assigned by PROPKA.",
    strike=False, tag="m2: N-terminal em pH 10")

sub(P[38], "(Valdés-Tresanco et ., 2021)", "(Valdés-Tresanco et al., 2021)", strike=False, tag="1.7 typo et al.")
append(P[38], "Neither MM-GBSA nor PRODIGY includes the conformational entropy of the peptide. Both are used here as "
              "relative descriptors of the modeled complexes, and the omission weighs most when a flexible linear peptide "
              "is compared with a cyclic one, since the entropy lost on binding differs between them.",
       tag="m3: entropia nos metodos")

# ---------------------------------------------------------------- resultados
append(P[66], "For those three sequences a paired difference cannot be interpreted at all. None of the four peptides "
              "shortlisted later is a polyglycine sequence.", tag="1.2b: polyGly sem controle")

novo_a = para_after(P[68],
    "Predicting seven crystallographic trypsin-inhibitor complexes from sequence alone separates recall from "
    "generalization. For 2PTC, 1SFI and 1AVW, all deposited long before the Boltz-2 training cutoff, the top-ranked "
    "model reproduced the deposited interface almost exactly (DockQ 0.98, 0.98 and 0.94; fnat 0.97-1.00; interface RMSD "
    "0.22-0.55 Å) and placed the P1 side chain in the specificity pocket. The fourth pre-cutoff complex, 1TAB, was not "
    "reproduced (DockQ 0.05) despite a confidence score of 0.915. On the three complexes released after the cutoff the "
    "top-ranked model was of medium quality for 8UO7 and 8WK1 (DockQ 0.65 and 0.67) and incorrect for 9CT1 (DockQ 0.05), "
    "even though one of the 15 models of 9CT1 reached DockQ 0.90. Since four of the seven structures are likely part of "
    "the training set, the three accurate results are better read as recall of known complexes than as evidence of "
    "generalization to new sequences (Supplementary Table SX).", tag="3.4 novo: Boltz x cristal (2.3a)")

novo_b = para_after(novo_a,
    "Re-ranking the same predictions by ipTM alone preserves the broad ordering but changes the winner. Across the 16 "
    "species-track combinations the two scores agree well (median Spearman 0.87 over all resistant candidates and 0.69 "
    "among the ten best per species), yet the leading candidate is the same in only 1 of 16 combinations at the first "
    "screening stage and in 7 of 16 among the ten best. The sign of the paired difference against scrambled controls "
    "agrees for 136 of 157 candidates (87%), although fewer candidates show a positive difference by ipTM (108) than by "
    "confidence score (123). The four shortlisted peptides remain within the top five by ipTM in the tracks where they "
    "were selected; cyclic GGHSE falls from first to fifth of ten, the only appreciable drop. On the crystallographic "
    "benchmark, taking the model with the highest ipTM rather than the highest confidence helps twice (1TAB, DockQ 0.05 "
    "to 0.53; 9CT1, 0.05 to 0.87), changes little in four complexes and hurts once (8UO7, 0.65 to 0.54). We report both "
    "metrics (Supplementary Table SY) and keep the original ranking.", tag="3.4 novo: ipTM (2.3b)")

novo_c = para_after(novo_b,
    "Holding the receptor fixed during sequence design changes which sequences are sampled. NGGRPDAP, GQNDS and GGKPGEP "
    "did not reappear in any of the 500 sequences generated for their backbones, while GGHSE was regenerated 241 times; "
    "position-wise amino acid distributions differed from the original run by a mean Jensen-Shannon distance of 0.31 to "
    "0.37. The scores moved far less. Re-folding each shortlisted peptide against the native receptor together with the "
    "ten best new sequences of its backbone placed the shortlisted peptides first, first, third and third of eleven by "
    "confidence score (NGGRPDAP, GQNDS, GGHSE and GGKPGEP) and second, first, fifth and first by ipTM. For GGHSE and "
    "GGKPGEP some of the new sequences scored above the shortlisted peptide, GGHSV at 0.933 against 0.902 being the "
    "clearest case. The shortlisted peptides are therefore not artefacts of receptor residues absent from the real "
    "targets, but neither are they uniquely good. Two caveats bound this comparison: the shortlisted peptides were "
    "originally chosen for a high Boltz-2 score whereas the new sequences were chosen by ProteinMPNN score, which "
    "favours the former, and the new sequences did not pass through the cleavage criterion (Supplementary Table SZ).",
    tag="3.4 novo: receptor fixo (2.2)")

sub(P[81], "MM-GBSA. The last three metrics were obtained from the pH 8.2 simulations.",
    "MM-GBSA. Δ is one of these six columns, so it contributes to the mean rank even though it was not used to choose "
    "candidates for simulation (Section 2.5). The last three metrics were obtained from the pH 8.2 simulations.",
    strike=False, tag="1.4: Fig. 6B inclui Delta")

# ---------------------------------------------------------------- discussao
append(P[103], "Comparison with deposited structures sharpens this point. The model placed BPTI, SFTI-1 and the Kunitz "
               "inhibitor on trypsin much as crystallography does, but all three complexes predate its training cutoff, "
               "and on the three complexes released afterwards the top-ranked pose was at best of medium quality. The "
               "confidence score also failed to select the correct pose in two complexes for which a correct pose was "
               "among the models generated. We therefore treat the predicted poses of the designed peptides as "
               "hypotheses to be tested rather than as structures.", tag="discussao 2.3a")

para_after(P[103],
    "The choice of ranking metric is not neutral either. The confidence score weights complex pLDDT four times as "
    "heavily as ipTM, and the receptor supplies most of the residues, so the score largely reports how well the protease "
    "was folded. Ranking by ipTM, which is specific to the interface, reorders the candidate lists and changes the "
    "leading candidate in almost every species-track combination, even though the two metrics correlate. That the four "
    "shortlisted peptides survive both rankings is the main reason we kept the original one, and we report the ipTM "
    "ranking alongside it rather than in its place.", tag="discussao 2.3b")

sub(P[105], "A particularly significant finding emerged from the sequence-based evaluation of proteolytic "
            "susceptibility.",
    "The sequence-based screen for proteolytic susceptibility gave the sharpest result of the study.",
    tag="humanizer: abre 105 sem enfase vazia")
append(P[105], "The enrichment in glycine follows from the same rule. Removing K, R, F, Y, W, L, M, A and V leaves "
               "little besides glycine, serine, proline and the acidic residues, and glycine accounts for 49.4% of the "
               "residues in the surviving linear set, with lysine and arginine down to 0.22% and always followed by "
               "proline. The composition of these candidates is set by the filter rather than discovered by it.",
       tag="1.2a: Gly e consequencia do criterio")

# ---------------------------------------------------------------- limitacoes (antes do fecho da discussao)
P113 = P[113]
lim = copy.deepcopy(P113._p)
for child in list(lim):
    if child.tag != qn("w:pPr"):
        lim.remove(child)
P113._p.addprevious(lim)
lim_par = Paragraph(lim, P113._parent)
_src = P113.runs[0]
_el = _clone_empty(_src._r)
lim.append(_el)
_run = Run(_el, lim_par)
_run.text = ("Several limitations bound these conclusions. Each complex was simulated once per pH condition for 10 ns, "
             "which suffices to see whether a predicted pose survives but not to observe association, dissociation, or "
             "the conformational sampling that the endpoint free-energy estimates assume. The calibration set consists "
             "of natural inhibitors much larger than the designed peptides, and the two short peptide inhibitors "
             "characterized experimentally in this system, GORE1 and GORE2, were not used as positive controls. MM-GBSA "
             "entered the aggregate ranking even though it favoured the natural inhibitor in only four of ten "
             "calibration pairs. Above all, no peptide was assayed: nothing reported here measures inhibition or "
             "stability in enzyme preparations or gut extracts.")
_run.font.color.rgb = RED
log.append(("paragrafo novo", "limitacoes (antes de 4. fecho)"))

# ---------------------------------------------------------------- conclusao
append(P[115], "We offer this work as a computational prioritization: the four peptides are ranked hypotheses, and none "
               "of them has yet been shown to inhibit a protease.", tag="1.1: fecho sem alegar inibicao")

# ---------------------------------------------------------------- referencia nova (m2)
ref = None
for p in d.paragraphs:
    if p.text.startswith("Gonçalves, J., Calixto"):
        ref = p
        break
if ref is None:
    raise SystemExit("ERRO: ancora da referencia nao encontrada")
para_after(ref, "Grimsley, G. R., Scholtz, J. M., and Pace, C. N. (2009). A summary of the measured pK values of the "
                "ionizable groups in folded proteins. Protein Sci. 18, 247-251. doi: 10.1002/pro.19",
           tag="referencia nova: Grimsley 2009 (m2)")

d.save(OUT)
print("salvo:", OUT)
print("%d alteracoes:" % len(log))
for kind, what in log:
    print("  -", kind, "|", what)
