#!/usr/bin/env bash
# Trajetoria com PBC tratado e peptideo inteiro junto ao receptor (obrigatorio antes de qualquer RMSD ou gmx_MMPBSA).
# Saida: md_pbc.xtc (so Protein = receptor + peptideo) e protein.tpr. Uso: scripts/postprocess_pbc.sh ID SEMENTE
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"; source config.env
cd "runs/$1/rep$2"
printf 'System\n' | $GMX trjconv -s md.tpr -f md.xtc -o md_nojump.xtc -pbc nojump
printf 'Protein\nProtein\n' | $GMX trjconv -s md.tpr -f md_nojump.xtc -o md_pbc.xtc -pbc mol -center -ur compact
rm -f md_nojump.xtc
echo "ok: runs/$1/rep$2/md_pbc.xtc"
