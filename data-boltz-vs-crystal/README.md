# Boltz-2 contra complexos cristalograficos (Revisor 2, ponto 2.3a)

Pergunta: o Boltz-2 reproduz o modo de ligacao experimental de complexos tripsina-inibidor?

| Referencia | PDB | Receptor / ligante | Liberacao | Observacao |
|---|---|---|---|---|
| 2PTC_BPTI | 2PTC | tripsina bovina / BPTI (58) | antiga | molde dos subsitios; calibracao |
| 1SFI_SFTI1 | 1SFI | tripsina bovina / SFTI-1 (14) | 1999 | molde dos subsitios; calibracao |
| 1AVW_SKTI | 1AVW | tripsina suina / SKTI (181) | 1997 | complexo do SKTI; a calibracao citou 1AVU (inibidor livre) |
| 1TAB_BBI | 1TAB | tripsina bovina / BBI de *Phaseolus* (82; 36 modelados) | 1990s | nao e o BBI de soja da calibracao |
| 8UO7_MVN | 8UO7 | tripsina bovina / microviridina J (13) | 2024 | peptideo do tamanho dos candidatos; ligacoes macrociclicas nao-canonicas nao modeladas pelo Boltz |
| 8WK1_DZ21K | 8WK1 | tripsina bovina / proteina tipo Kunitz de *Durio* (194) | 2024 | |
| 9CT1_M271 | 9CT1 | tripsina suina / Kunitz-STI M271 (195) | 2025 | |

Cuidados para a resposta ao revisor
- Dos seis inibidores da calibracao, so BPTI e SFTI-1 tem a estrutura de complexo com tripsina bovina citada no manuscrito
  (1AVU, 4J2K e 1BBI sao inibidores livres). Isto precisa constar no texto.
- 2PTC e 1SFI foram os moldes dos subsitios: recuperar essas poses nao e teste independente.
- Complexos liberados antes da data de corte de treino do Boltz-2 podem estar no conjunto de treino; so 8UO7, 8WK1 e 9CT1
  sao posteriores. **Conferir a data de corte no artigo do Boltz-2 antes de afirmar isso na carta.**
- 8UO7 tem ligacoes nao-canonicas (microviridina); se o Boltz errar, a causa pode ser a quimica e nao a pose.

Uso
```
python scripts/boltz_vs_crystal.py selftest     # valida as metricas (local, sem Boltz)
python scripts/boltz_vs_crystal.py make         # regenera YAML e manifest
bash scripts/run_boltz_vs_crystal.sh            # servidor: 3 sementes x 5 amostras + analise
python scripts/boltz_vs_crystal.py analyze --pred-dir <saidas do boltz>
```
Saida: `results/results.csv` e `results.json`, uma linha por modelo (L-rms, i-rms, fnat, DockQ, classe CAPRI, P1 no S1,
distancia C(P1)-OG Ser195, ponta de P1-Asp189, confianca do Boltz). Resumo por referencia impresso no terminal.
