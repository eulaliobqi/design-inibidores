#!/usr/bin/env bash
# 2.2: ProteinMPNN com receptor fixo nos 4 esqueletos + Boltz-2 nos finalistas e top-10. Rodar em screen no servidor.
set -o pipefail
cd "$(dirname "$0")/.."
OUT=data-sens-receptor-fixo
source ~/miniforge3/etc/profile.d/conda.sh
conda activate protein_design_env
python scripts/sens_receptor_fixo.py mpnn --out $OUT || exit 1
python scripts/sens_receptor_fixo.py yaml --out $OUT || exit 1
conda activate boltz2-env
for seed in 1 2 3; do
  for try in 1 2; do
    timeout 120m boltz predict $OUT/boltz_yaml --model boltz2 --out_dir $OUT/boltz_out/seed$seed --seed $seed \
      --diffusion_samples 5 --recycling_steps 3 --sampling_steps 200 --use_potentials --use_msa_server \
      --output_format pdb --preprocessing-threads 1 && break
  done
done
conda activate protein_design_env
python scripts/sens_receptor_fixo.py analyze --out $OUT
echo SENS_DONE
