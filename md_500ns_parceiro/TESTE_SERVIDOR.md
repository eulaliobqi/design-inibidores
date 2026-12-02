# Teste do pacote (02/12/2026, servidor, RTX 5070 Ti, GROMACS 2025.4)

Rodado com `NS=1` e `NTOMP=8` numa cópia do pacote (só `config.env` mudou); os valores do pacote não foram alterados.

| Peptídeo | Montagem | NVT+NPT | Produção 1 ns | Desempenho (md.log) |
|---|---|---|---|---|
| GQNDS_L (linear) | ok, N-terminal neutro (`GLY-NH2`), C-terminal `COO-` | ok | ok, `DONE` | 164,5 ns/dia (0,146 h/ns) |
| GGKPGEP_M (cíclico) | ok, anel fechado pelo pdb2gmx (C–N 1,32 Å, 7 CMAP) | ok | ok, `DONE` | 320 ns/dia (0,075 h/ns) |
| NGGRPDAP_L | montagem e minimização ok | não rodado | n/a | n/a |
| GGHSE_M | montagem e minimização ok | não rodado | n/a | n/a |

- Saída: 21 quadros em 1 ns (um a cada 50 ps), 4,4 MB; `scripts/postprocess_pbc.sh` gerou `md_pbc.xtc` (só Protein).
- **Desempenho não é confiável para planejar.** São corridas de 1 ns, com início do mdrun contando, e as duas diferem 2x com sistemas de tamanho parecido. Se valesse o intervalo, 500 ns levariam ~37 a ~73 h por réplica, ou ~450 a ~880 h de GPU para as 12. A máquina do parceiro é outra; medir lá com um `NS=5` antes.
- **Não testado:** retomada de checkpoint com `md.cpt` (o teste terminou sem interrupção), `JOBS > 1`, e os dois outros peptídeos além da montagem.
