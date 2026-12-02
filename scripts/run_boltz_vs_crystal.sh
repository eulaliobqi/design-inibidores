#!/bin/bash
# run_boltz_vs_crystal.sh -- Boltz-2 contra complexos cristalograficos (resposta ao Revisor 2, ponto 2.3a)
# Usa os YAML de data-boltz-vs-crystal/boltz_yaml (gerados por: python scripts/boltz_vs_crystal.py make).
# 3 sementes x 5 amostras de difusao por complexo, mesmos parametros dos pipelines de candidatos.
# MSA pelo servidor publico (como na calibracao B0.5); ligantes <= 20 aa usam msa vazio.
# Uso (servidor, apos git pull):  screen -S bz-crystal ; bash scripts/run_boltz_vs_crystal.sh
set -e
cd ~/design-inibidores
source ~/miniforge3/etc/profile.d/conda.sh
conda activate boltz2-env
Y=data-boltz-vs-crystal/boltz_yaml
OUT=data-boltz-vs-crystal/boltz_out
for seed in 1 2 3; do
  for i in 1 2; do
    n=$(ls $OUT/seed$seed/boltz_results_boltz_yaml/predictions 2>/dev/null | wc -l)
    [ "$n" -ge "$(ls $Y/*.yaml | wc -l)" ] && break
    echo "[seed $seed] $(date) tentativa $i ($n prontos)"
    timeout 90m boltz predict $Y --model boltz2 --out_dir $OUT/seed$seed --seed $seed \
      --diffusion_samples 5 --recycling_steps 3 --sampling_steps 200 --use_potentials \
      --use_msa_server --output_format pdb --preprocessing-threads 1 || true
  done
done
conda activate protein_design_env   # precisa de biopython e numpy
python scripts/boltz_vs_crystal.py analyze --pred-dir $OUT --out data-boltz-vs-crystal/results
