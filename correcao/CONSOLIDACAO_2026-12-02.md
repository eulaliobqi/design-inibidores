# Consolidação (02/12/2026) — resposta aos revisores, manuscrito 2051827

## 1. Feito e com resultado

**2.3a Boltz-2 contra cristais** (`scripts/boltz_vs_crystal.py`, `data-boltz-vs-crystal/`; 7 complexos × 15 modelos = 105, sem falhas). Modelo de maior confiança:

| Complexo | DockQ | CAPRI | L-rms (Å) | i-rms (Å) | fnat | P1 |
|---|---|---|---|---|---|---|
| 2PTC BPTI | 0,98 | alta | 0,75 | 0,22 | 0,97 | ok |
| 1SFI SFTI-1 | 0,98 | alta | 0,75 | 0,33 | 1,00 | ok |
| 1AVW SKTI | 0,94 | alta | 1,39 | 0,55 | 0,97 | ok |
| 1TAB BBI | 0,05 | incorreta | 21,57 | 10,23 | 0,00 | errado |
| 8UO7 microviridina | 0,65 | média | 5,55 | 1,79 | 0,83 | ok |
| 8WK1 | 0,67 | média | 4,43 | 1,46 | 0,72 | n/d |
| 9CT1 | 0,05 | incorreta | 21,31 | 12,09 | 0,00 | n/d |

Só os três primeiros entram na carta (decisão do usuário: só o que se confirmou com confiança). BPTI e SFTI-1 não são independentes (foram moldes dos subsítios). BBI (1TAB) é um dos seis inibidores do Métodos 2.2 e falhou; recomendado declarar. Rascunho: `RESPOSTA_2.3a_Boltz_vs_cristal.md`.

**2.3b confiança × ipTM** (`scripts/rerank_iptm.py`, `scripts/export_rank_iptm.py`; só dados existentes). `confidence_score = (4·pLDDT + ipTM)/5` (conferido nos dados), logo 80% é pLDDT do complexo, dominado pelo receptor. Spearman mediano 0,87 (E1) e 0,69 (E2); top-1 igual em 1/16 (E1) e 7/16 (E2); delta contra embaralhados com mesmo sinal em 136/157. Os 4 finalistas ficam entre os 5 primeiros por ipTM nas frentes escolhidas. No cristal, o top-1 por ipTM acertou onde a confiança errou (1TAB 0,53 contra 0,05; 9CT1 0,87 contra 0,05), mas são só 7 complexos. **Decisão do usuário: o ranking do manuscrito não muda**; o ipTM fica como análise suplementar em `correcao/ranking_iptm/`. Rascunho: `RESPOSTA_2.3b_ipTM.md`.

**Pacote da MD** (`md_500ns_parceiro/`, 4 finalistas × 3 sementes × 500 ns = 12 corridas): NGGRPDAP (linear, *A. gemmatalis*), GQNDS (linear, *O. nubilalis*), GGHSE (cíclico, *S. frugiperda*), GGKPGEP (cíclico, *A. gemmatalis*). pH 10, CHARMM36, sementes 101/202/303. Diferenças em relação aos 10 ns do manuscrito, a declarar nos Métodos: NPT com C-rescale + `refcoord_scaling=com`; quadro a cada 50 ps. Teste de 1 ns no servidor: GQNDS e GGKPGEP passaram em montagem, NVT, NPT, produção e pós-processamento PBC; NGGRPDAP e GGHSE só montagem e minimização. Desempenho (164 e 320 ns/dia) não é confiável; 500 ns ≈ 37–73 h por réplica. Arquivo para envio: `md_500ns_parceiro_20261202.tar.gz` (+ `.sha256`, fora do git), gerado por `md_500ns_parceiro/empacotar.sh`.

## 2. Achado para o item 2.2 (ainda não executado)

No ProteinMPNN original o receptor **foi redesenhado**: o cabeçalho do FASTA do NGGRPDAP traz `fixed_chains=[], designed_chains=['A','B']`, com recuperação de sequência ~0,40. O YAML do Boltz-2 usa a sequência **nativa** (conferido só para NGGRPDAP; os outros 3 não foram conferidos). Teste proposto: mesmos 4 esqueletos (`len8_design_0`, `len7_design_9`, `len5_design_9`, `len5_design_7`), cadeia A fixa, 500 sequências, T=0,1, ruído 0,05, sem C/X; re-dobrar no Boltz-2 o finalista + 10 melhores por esqueleto (40 complexos × 15 predições). **Aguarda confirmação do usuário para lançar.**

## 3. O que falta

- **MD (parceiro):** 1.3, 1.5, 2.4, 2.5, 2.6, Fig. 8 nova, 1.2c, reescrita das Seções 3.5–3.8 e do abstract. Controles (embaralhados e GORE1/GORE2) **não estão no pacote**.
- **Cálculo:** 2.2.
- **Texto/figura (não conferidos; o usuário não confirmou se já fez):** 1.1, 1.2a/b, 1.4, 1.6, 1.7, 2.1, 2.7, m1, m2, m3.
- **Antes de usar a carta:** verificar o corte de treino do Boltz-2 (citei junho de 2023 de memória, sem verificar); conferir 1AVU (Métodos) contra 1AVW (usado aqui); conferir "ipTM 10/10 na calibração"; o P1 "n/d" de 8WK1 e 9CT1 não foi investigado; as tabelas suplementares SX e SY não existem.
- **Fechamento:** auditoria de números, cruzamento citações × referências, versão com alterações marcadas e carta ponto a ponto.

## 4. Estado do git e do servidor

- Commits locais: `8c4b121` (2.3a, **pushado e já com pull no servidor**), `25ee51d`, `a2226da`, `b6bb08a`, `b14387c`, `077ca8f`, `96600f2` (**sem push**; servidor sem pull).
- Servidor, alterações de sistema desta sessão: driver NVIDIA 595.58.03 instalado pelo `.run` (módulo aberto, sem DKMS, construído só para o kernel 6.19.8; **reinstalar após atualizar o kernel**); pacotes nvidia do Debian removidos; `chromium` removido como efeito colateral (não reinstalado); app streamlit `concurso-rag` parado.
- Servidor, restos de teste: `~/md_teste_parceiro/` (cópia do pacote com as corridas de 1 ns), `/tmp/scp_backup_boltz/`, `/tmp/nvinst`.
- Arquivos do Boltz-2 de cristal ficam só no servidor: `data-boltz-vs-crystal/boltz_out/` (105 modelos) e logs.
- A senha sudo do servidor foi digitada no chat; não foi gravada em arquivo nem memória. Considere trocá-la.
