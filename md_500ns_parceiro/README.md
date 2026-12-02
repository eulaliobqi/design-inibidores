# MD de 500 ns, 3 sementes por peptídeo (resposta aos revisores 1.3, 2.4, 2.5)

4 peptídeos × 3 sementes × 500 ns = **12 simulações**. Mesmo protocolo dos 10 ns do manuscrito (CHARMM36 + TIP3P, KCl 0,10 M, 300 K, pH 10), exceto os itens marcados "diferença" abaixo.

| ID | Peptídeo | Frente | Espécie-alvo (receptor) |
|---|---|---|---|
| `NGGRPDAP_L` | NGGRPDAP | linear | *Anticarsia gemmatalis* |
| `GQNDS_L` | GQNDS | linear | *Ostrinia nubilalis* |
| `GGHSE_M` | GGHSE | macrociclo cabeça-cauda | *Spodoptera frugiperda* |
| `GGKPGEP_M` | GGKPGEP | macrociclo cabeça-cauda | *Anticarsia gemmatalis* |

Sementes: 101, 202, 303 (definem as velocidades iniciais; ver `jobs.txt`). Estrutura de partida: complexo Boltz-2 em `inputs/<ID>/complex.pdb` (cadeia A = tripsina, cadeia B = peptídeo).

## O que é preciso na máquina

- GROMACS ≥ 2024 (o `pdb2gmx` fecha o anel do macrociclo só a partir daí), com GPU CUDA de preferência.
- PDB2PQR 3.x (`pdb2pqr30`, com PROPKA), Python 3 e Linux (o `pdb2gmx` é conduzido por pseudo-terminal).
- O campo de força CHARMM36 do grupo, `charmm36-feb2026_cgenff-5.0.ff` (18 MB), **não vai neste pacote**. Copiar do servidor (`~/gromacs/Milena-MD/ff/`) para `ff/` aqui, ou apontar `FF_DIR` em `config.env`.

## Como rodar

```bash
cp -r <ff do grupo>/charmm36-feb2026_cgenff-5.0.ff ff/
# editar config.env (caminho do gmx, mpirun, threads, GPU)
scripts/check_env.sh                      # confere ferramentas, campo de força, GPU, entradas
screen -S md500                           # rodar sempre dentro de screen/tmux
JOBS=1 scripts/run_all.sh                 # as 12, uma de cada vez; JOBS=2 roda 2 em paralelo
# ou uma só:  scripts/run_replicate.sh GGHSE_M 101
```

Cada réplica retoma sozinha de `md.cpt` (checkpoint a cada 15 min) se o job cair: basta rodar o mesmo comando de novo. Terminada, a pasta ganha o arquivo `DONE`.

Fluxo por peptídeo: monta o sistema e minimiza **uma vez** (`runs/<ID>/system/`); cada réplica copia isso, faz NVT de 200 ps com `gen_seed` próprio, NPT de 500 ps e produção de 500 ns. Todas as réplicas de um peptídeo partem da mesma estrutura minimizada e divergem pelas velocidades; elas não são independentes do ponto de vista da pose inicial.

## Diferenças em relação aos 10 ns do manuscrito (declarar nos Métodos)

1. **Barostato da equilibração NPT: C-rescale + `refcoord_scaling = com`** (nos 10 ns era Parrinello-Rahman). A produção segue com Parrinello-Rahman. Foi a correção que o projeto já tinha decidido aplicar na MD longa.
2. **Saída: um quadro a cada 50 ps** (nos 10 ns era a cada 5 ps), sistema inteiro em `md.xtc`. Pedido do plano: ≥ 1 quadro/100 ps.
3. **N-terminal do peptídeo linear: neutro em pH 10 (`nterm = auto`).** Nos 10 ns do manuscrito os lineares usaram NH3+ nos dois pH (conferido nos `build_report.json`: nenhum com N-terminal neutro; a Seção 2.6 do manuscrito diz o mesmo). Aqui o N-terminal fica neutro porque o pKa do α-amino fica perto de 7,7 e o revisor 2 apontou isso (item m2). Isso muda a comparação direta com os 10 ns nos dois lineares; para manter o N-terminal carregado como antes, trocar `nterm="auto"` por `"charged"` em `scripts/prepare_system.sh`. Os dois cíclicos não têm extremidades.

## O que devolver

Por réplica (`runs/<ID>/rep<SEMENTE>/`): `md.xtc`, `md.tpr`, `md.edr`, `md.log`, `md.cpt`, `md.gro`, mais `topol.top`/`*.itp`, `build_report.json` (em `system/`) e os `.log` de `logs/`. Tamanho: ~0,2 MB por quadro medido no teste (sistema inteiro); 10.000 quadros em 500 ns ≈ 2 GB de `md.xtc` por réplica, ~25 GB para as 12 (extrapolação do teste, não medido em 500 ns).

**Antes de qualquer RMSD ou gmx_MMPBSA**, tratar PBC: `scripts/postprocess_pbc.sh <ID> <SEMENTE>` gera `md_pbc.xtc` (`-pbc nojump`, depois `-pbc mol -center -ur compact`, só Protein). O RMSD sem isso já deu artefato antes neste projeto.

## Não incluído (decidir antes de gastar GPU)

O plano (seção 0) prevê também controles: embaralhados de cada finalista e GORE1/GORE2 contra *A. gemmatalis* e *S. frugiperda*. Não estão neste pacote. Para adicioná-los: colocar `inputs/<ID>/complex.pdb` e uma linha por réplica em `jobs.txt`; o sufixo `_L` ou `_M` do ID escolhe linear ou cíclico.

## Teste do pacote

Ver `TESTE_SERVIDOR.md` (resultado do teste curto feito antes de enviar).
