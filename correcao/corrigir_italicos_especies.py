"""
corrigir_italicos_especies.py -- poe em italico os nomes cientificos no manuscrito (texto, tabelas e
legendas) e troca as Figuras 5 e 8 pelas versoes regeradas com a especie em italico.

Sem marcacao em vermelho: italico e' correcao tipografica, nao alteracao de conteudo (pedido do
usuario em 02/12/2026). Nomes de ordem e familia (Lepidoptera, Noctuidae, Crambidae...) ficam em
redondo, como manda a convencao; so genero e epiteto vao para italico.

As Figuras 5 e 8 sao as unicas com nome de especie desenhado dentro da imagem. Os geradores
(`manuscript/figures/make_figures_e2_md.py` e `make_figures_final.py`) foram ajustados para usar
`frontiers_style.italic_species`, e as imagens novas tem exatamente o mesmo tamanho das antigas
(conferido: as antigas eram byte a byte iguais as embutidas no .docx submetido).

Uso: python correcao/corrigir_italicos_especies.py
"""
import copy
import re
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.text.run import Run

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "correcao" / "2051827_Manuscript_R2_correcoes_em_vermelho.docx"
FIGS = ROOT / "manuscript" / "figures" / "final"
NOVAS = {"image5.png": FIGS / "Figure5_MD_screen.png",
         "image8.png": FIGS / "Figure8_candidate_poses.png"}

GENERO = ("Spodoptera|Ostrinia|Diatraea|Chrysodeixis|Heliothis|Plutella|Anticarsia|Helicoverpa|"
          "Manduca|Bombyx|Enterolobium|Trichoplusia|Lymantria")
EPITETO = ("frugiperda|litura|cosmioides|nubilalis|saccharalis|includens|virescens|xylostella|"
           "gemmatalis|armigera|sexta|mori|contortisiliquum|dispar")
# binomio completo ou abreviado ("S. frugiperda", "S.frugiperda"); o epiteto e' lista fechada, entao
# iniciais de autor ("G. dos Santos") nao entram. Glycine fica de fora de proposito: no texto aparece
# so como o aminoacido glicina.
RE_BIN = re.compile(r"\b(?:(?:%s)|[A-Z]\.)\s?(?:%s)\b" % (GENERO, EPITETO))
RE_GEN = re.compile(r"\b(?:%s)\b(?!\s*(?:%s))" % (GENERO, EPITETO))


def _split_and_italicize(p, start, end):
    """Poe italico no trecho [start, end) do paragrafo, cortando runs quando preciso."""
    pos = 0
    for r in list(p.runs):
        s, e = pos, pos + len(r.text)
        pos = e
        if e <= start or s >= end:
            continue
        a, b = max(start, s) - s, min(end, e) - s
        if a == 0 and b == len(r.text):
            r.italic = True
            continue
        pre, mid, suf = r.text[:a], r.text[a:b], r.text[b:]
        r.text = pre
        anchor = r._r
        for piece, ital in ((mid, True), (suf, None)):
            if not piece:
                continue
            el = copy.deepcopy(r._r)
            for child in list(el):
                if child.tag != qn("w:rPr"):
                    el.remove(child)
            anchor.addnext(el)
            nr = Run(el, r._parent)
            nr.text = piece
            if ital:
                nr.italic = True
            anchor = el
        if not pre:
            r._r.getparent().remove(r._r)
        return  # offsets mudaram: o chamador refaz a varredura


def fix_paragraph(p):
    """Devolve quantos trechos foram italicizados neste paragrafo."""
    n = 0
    while True:
        full = "".join(r.text for r in p.runs)
        if not full:
            return n
        estado = [bool(r.italic) for r in p.runs for _ in r.text]
        alvo = None
        for rx in (RE_BIN, RE_GEN):
            for m in rx.finditer(full):
                if not all(estado[m.start():m.end()]):
                    alvo = m
                    break
            if alvo:
                break
        if alvo is None:
            return n
        _split_and_italicize(p, alvo.start(), alvo.end())
        n += 1
        if n > 200:
            raise SystemExit("ERRO: laco sem fim em %r" % full[:60])


def todos_paragrafos(d):
    yield from d.paragraphs
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                yield from c.paragraphs


d = Document(DOC)
total = 0
exemplos = []
for p in todos_paragrafos(d):
    antes = "".join(r.text for r in p.runs)
    k = fix_paragraph(p)
    if k:
        total += k
        if len(exemplos) < 8:
            exemplos.append((k, antes[:70]))
print("trechos italicizados: %d" % total)
for k, ex in exemplos:
    print("  %dx | %s" % (k, ex))

trocadas = []
for part in d.part.package.iter_parts():
    nome = str(part.partname).rsplit("/", 1)[-1]
    if nome in NOVAS:
        novo = NOVAS[nome]
        if not novo.exists():
            raise SystemExit("ERRO: falta %s" % novo)
        part._blob = novo.read_bytes()
        trocadas.append((nome, novo.name, len(part._blob) // 1024))
print("figuras trocadas:", trocadas)
if len(trocadas) != len(NOVAS):
    raise SystemExit("ERRO: nem todas as figuras foram trocadas")

d.save(DOC)
print("salvo:", DOC)
