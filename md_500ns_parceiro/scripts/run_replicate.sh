#!/usr/bin/env bash
# Uma replica: NVT (200 ps, velocidades novas pela semente) -> NPT (500 ps) -> producao de NS ns. Retoma de checkpoint.
# Uso: scripts/run_replicate.sh ID SEMENTE      (ex.: scripts/run_replicate.sh GGHSE_M 101)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
source config.env
ID="$1"; SEED="$2"
scripts/prepare_system.sh "$ID"
REP="runs/$ID/rep$SEED"
if [[ ! -d "$REP" ]]; then mkdir -p "$REP"; cp -a "runs/$ID/system/." "$REP/"; fi
cd "$REP"
NSTEPS=$(( NS * 500000 ))
sed "s/@SEED@/$SEED/" "$ROOT/mdp/nvt.mdp" > nvt.mdp
cp "$ROOT/mdp/npt.mdp" npt.mdp
sed "s/@NSTEPS@/$NSTEPS/" "$ROOT/mdp/md.mdp" > md.mdp
step() { echo "[$ID seed $SEED] $(date '+%F %T') $1"; }
if [[ ! -f nvt.gro ]]; then
  step NVT
  $GMX grompp -f nvt.mdp -c minim.gro -r minim.gro -p topol.top -o nvt.tpr -maxwarn 2
  $MPIRUN $GMX mdrun -deffnm nvt -ntomp "$NTOMP" $GPU_FLAGS
fi
if [[ ! -f npt.gro ]]; then
  step NPT
  $GMX grompp -f npt.mdp -c nvt.gro -r nvt.gro -t nvt.cpt -p topol.top -o npt.tpr -maxwarn 2
  $MPIRUN $GMX mdrun -deffnm npt -ntomp "$NTOMP" $GPU_FLAGS
fi
if [[ ! -f md.gro ]]; then
  [[ -f md.tpr ]] || $GMX grompp -f md.mdp -c npt.gro -t npt.cpt -p topol.top -o md.tpr -maxwarn 2
  step "producao ${NS} ns"
  # -cpt 15: checkpoint a cada 15 min. Se md.cpt existe, retoma e acrescenta aos mesmos arquivos (-append).
  CPI=""; [[ -f md.cpt ]] && CPI="-cpi md.cpt"
  $MPIRUN $GMX mdrun -deffnm md -ntomp "$NTOMP" $GPU_FLAGS -cpt 15 $CPI
fi
step "concluida"
touch DONE
