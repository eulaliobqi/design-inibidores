#!/usr/bin/env bash
# Gera o arquivo a enviar ao parceiro: md_500ns_parceiro_AAAAMMDD.tar.gz + .sha256 (na pasta acima desta).
# Leva: inputs/ (4 complexos), mdp/, scripts/, config.env, jobs.txt, candidates.tsv, README, TESTE_SERVIDOR, CHECKSUMS_inputs.sha256.
# NAO leva runs/, logs/ nem o campo de forca, a menos que se passe --com-ff <pasta .ff> (18 MB; so' se o grupo
# puder redistribuir o campo de forca).
# Uso: ./empacotar.sh [--com-ff ~/gromacs/Milena-MD/ff/charmm36-feb2026_cgenff-5.0.ff]
set -euo pipefail
cd "$(dirname "$0")"
FF=""; [[ "${1:-}" == "--com-ff" ]] && FF="${2:?informe a pasta .ff}"
# confere: 4 complexos com cadeias A e B, e 12 jobs
for d in inputs/*/; do
  id=$(basename "$d"); f="$d/complex.pdb"
  [[ -s "$f" ]] || { echo "ERRO: $f ausente"; exit 1; }
  # coluna 22 do PDB = cadeia
  [[ -n $(awk '/^ATOM/ && substr($0,22,1)=="A"{print 1; exit}' "$f") && -n $(awk '/^ATOM/ && substr($0,22,1)=="B"{print 1; exit}' "$f") ]] \
    || { echo "ERRO: $f sem cadeia A ou B"; exit 1; }
done
[[ $(grep -c . jobs.txt) -eq 12 ]] || { echo "ERRO: jobs.txt deveria ter 12 linhas"; exit 1; }
sha256sum inputs/*/complex.pdb > CHECKSUMS_inputs.sha256
STAMP=$(date +%Y%m%d); NAME=md_500ns_parceiro; OUT="../${NAME}_${STAMP}.tar.gz"
TMP=$(mktemp -d); mkdir "$TMP/$NAME"
cp -r inputs mdp scripts config.env jobs.txt candidates.tsv README.md TESTE_SERVIDOR.md CHECKSUMS_inputs.sha256 "$TMP/$NAME/"
if [[ -n "$FF" ]]; then mkdir "$TMP/$NAME/ff"; cp -r "$FF" "$TMP/$NAME/ff/"; fi
tar czf "$OUT" -C "$TMP" "$NAME"; rm -rf "$TMP"
( cd .. && sha256sum "$(basename "$OUT")" > "$(basename "$OUT").sha256" )
echo "pronto: $OUT ($(du -h "$OUT" | cut -f1))"; cat "$OUT.sha256"
echo "Conteudo:"; tar tzf "$OUT" | grep -v '/$' | head -40
