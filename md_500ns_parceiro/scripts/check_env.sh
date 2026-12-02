#!/usr/bin/env bash
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"; source config.env
echo "GROMACS:"; $GMX --version 2>&1 | grep -E "GROMACS version|GPU support|MPI library:"
echo "PDB2PQR: $($PDB2PQR --version 2>&1 | head -1)"
echo "mpirun: $($MPIRUN --version 2>&1 | head -1)"
[[ -f "$FF_DIR/forcefield.itp" ]] && echo "campo de forca: OK ($FF_DIR)" || echo "campo de forca: AUSENTE em $FF_DIR"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader 2>/dev/null || echo "sem GPU NVIDIA visivel"
for d in inputs/*/; do echo "entrada: $(basename $d) $(grep -c ^ATOM $d/complex.pdb) atomos"; done
