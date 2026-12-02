#!/usr/bin/env bash
# Monta o sistema (CHARMM36 + TIP3P + KCl 0,10 M, pH da config) e minimiza, UMA vez por peptideo.
# Uso: scripts/prepare_system.sh ID        (ID = pasta em inputs/, ex.: GGHSE_M)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
source config.env
ID="$1"; SYS="runs/$ID/system"
CYC=""; [[ "$ID" == *_M ]] && CYC="--cyclic"
if [[ -f "$SYS/minim.gro" ]]; then echo "[$ID] sistema ja preparado"; exit 0; fi
mkdir -p "$SYS"
python3 - <<PY
import sys; sys.path.insert(0, "scripts")
import build_system_charmm as b, json
rep = b.build("inputs/$ID/complex.pdb", "$SYS", ph=float("$PH"), cyclic=bool("$CYC"), gmx="$GMX",
              pdb2pqr="$PDB2PQR", ff_dir="$FF_DIR", nterm="auto")
print(json.dumps({k: rep[k] for k in ("peptide","nterm_neutral","ring","n_receptor_res") if k in rep}, indent=1))
PY
cp mdp/minim.mdp "$SYS/"
cd "$SYS"
$GMX grompp -f minim.mdp -c solv_ions.gro -p topol.top -o minim.tpr -maxwarn 2
$MPIRUN $GMX mdrun -deffnm minim -ntomp "$NTOMP"
echo "[$ID] sistema pronto: $SYS/minim.gro"
