"""
gerar_checklist_revisores_pt.py -- versao em portugues de Checklist_Revisores_Eulalio.docx (pergunta do revisor em texto
literal (EN) + traducao livre, resposta proposta em PT, tarefas). Reaproveita dados e estados de gerar_checklist_revisores.py.
A carta ao periodico deve ir em INGLES (usar a versao EN); esta serve para leitura e conferencia.
Uso: python correcao/gerar_checklist_revisores_pt.py
"""
from pathlib import Path
src = (Path(__file__).parent / "gerar_checklist_revisores.py").read_text(encoding="utf-8").split("doc = Document()")[0]
exec(compile(src, "gerar_checklist_revisores.py", "exec"))   # define ROOT, Q, I, D, P, N, Document, helpers de import

PT = {
 "R1.1": ("Chamar de 'inibidores' sem ensaio; reenquadrar",
  "Sem ensaios de inibição ou de proteólise, não chame esses peptídeos de 'inibidores' nem afirme estabilidade proteolítica. Ou acrescentem dados bioquímicos de inibição e de clivagem dos quatro peptídeos selecionados (e de variantes lineares/cíclicas/controles principais), ou reenquadrem o título e o texto estritamente como um estudo computacional de benchmarking e priorização.",
  "Concordamos. O manuscrito agora está enquadrado como um estudo computacional de priorização. O título passa a ser 'Structure-guided de novo design of candidate peptides targeting digestive trypsins of lepidopteran pests: a computational prioritization study'; 'proteolytic stability' saiu das palavras-chave; e o resumo, a introdução, a discussão e a conclusão agora usam 'inibidor' só para os inibidores naturais e 'peptídeos candidatos' para as sequências desenhadas. O resumo declara que não foram medidas atividade inibitória nem estabilidade proteolítica. Ensaios de inibição enzimática e de clivagem são o passo seguinte e estão fora do escopo deste trabalho computacional.",
  ["Trocar o título", "Palavras-chave: 'proteolytic stability' -> 'cleavage-resistance motifs'; incluir 'computational prioritization'",
   "Resumo: frase final 'no inhibitory activity or proteolytic stability was measured'", "Trocar 'peptide inhibitors' por 'candidate peptides' nos 8 trechos listados (§1 do documento de correções)",
   "O resumo já diz 'peptide candidates' e 'experimental validation is needed' (R1)"]),
 "R1.2a": ("Banir KRFYWLMAV remove âncoras P1 e enriquece Gly",
  "Expliquem como banir os resíduos canônicos de clivagem (KRFYWLMAV, fora as regras de Pro e de Ile C-terminal) elimina as âncoras P1 da tripsina e enriquece cadeias curtas ricas em glicina (49,4% de Gly na frente L; 85,9% de Gly nas 147 sequências cíclicas discordantes quanto ao motivo),",
  "O critério de resistência à clivagem remove K e R (P1 da tripsina), F, Y, W, L e M (quimotripsina e elastase-2) e A e V (elastase-1). Portanto, exclui por construção os resíduos P1 canônicos dos inibidores de tripsina, e o conjunto sobrevivente é enriquecido em glicina (49,4% dos resíduos na frente L) e quase sem K/R (0,22%, sempre seguidos de prolina). Isso é uma consequência direta do critério e uma troca explícita entre o reconhecimento P1–S1 canônico e a resistência prevista à clivagem, não um achado independente. O GGKPGEP, o único finalista com resíduo básico, é o caso que testa essa troca. Acrescentamos isso à Discussão.",
  ["Números já no texto: K/R em 4,3% das sequências resistentes; 0,22% dos resíduos; Gly 49,4% (Seção 3.3)", "Colar o parágrafo da Discussão (§2 do documento de correções)",
   "Conferir o 85,9% de Gly do conjunto cíclico discordante citado pelo revisor (não achei no R1)"]),
 "R1.2b": ("PolyGly sem controle embaralhado válido",
  "tratem os acertos de poliglicina sem controles embaralhados válidos,",
  "Os candidatos de poliglicina (dois lineares e um cíclico entre os 80 por frente) não podem ser embaralhados; logo, a diferença pareada deles é indefinida. Declaramos isso explicitamente e registramos que nenhum dos quatro candidatos finais é poliglicina. Registramos também que, para essas sequências, uma diferença pareada positiva não pode ser interpretada.",
  ["O texto já admite os 3 polyGly sem embaralhado", "Acrescentar 'none of the four finalists is polyglycine' (conferido: NGGRPDAP, GQNDS, GGHSE, GGKPGEP)",
   "Opcional: controle alternativo (um Gly trocado por resíduo permitido) para os polyGly; se não for feito, declarar a limitação"]),
 "R1.2c": ("Custo de entropia conformacional",
  "e considerem os custos de entropia conformacional.",
  "Agora declaramos nos Métodos 2.6 que os valores de MM-GBSA e PRODIGY não incluem a entropia conformacional do peptídeo, e discutimos a consequência para a comparação entre peptídeos lineares flexíveis e cíclicos. Além disso, os 500 ns permitem estimar a flexibilidade (RMSF, número de clusters conformacionais) como um indicador qualitativo. [completar depois da MD]",
  ["A Discussão já tem o parágrafo sobre entropia (Genheden e Ryde 2015; Drake e Pettitt 2018; Wand e Sharp 2018)", "Frase nos Métodos 2.6 (ver m3)", "RMSF e nº de clusters dos 500 ns (depende da MD)"]),
 "R1.3": ("Dependência da distância inicial; réplicas e trajetórias longas",
  "Simulações únicas de 10 ns dependem fortemente da distância inicial a Asp189 (rho = −0,63; 0/39 simulações iniciadas a >4,0 Å atingiram ocupância ≥0,70 na segunda metade em pH 10,0) e não mostram deslocamento significativo entre pH 8,2 e 10,0 (Wilcoxon p = 0,16 para distância, p = 0,88 para ocupância). Façam réplicas com várias sementes e trajetórias mais longas (200–500 ns) para os candidatos selecionados e os controles, e mantenham cautelosas as afirmações sobre robustez ao pH, deslocamentos de registro K/R-Pro versus Gly-K/R e quadros de ataque iminente.",
  "[completar depois das simulações] Rodamos três réplicas independentes de 500 ns para cada um dos quatro candidatos. Reportamos, por réplica, se o peptídeo permanece em S1 ou entra nele, o tempo de residência e se o resultado depende da pose inicial. As afirmações sobre robustez ao pH, deslocamentos de registro K/R–Pro versus Gly–K/R e conformações de ataque iminente foram mantidas cautelosas e limitadas ao que as réplicas sustentam.",
  ["Pacote da MD pronto: 4 peptídeos x 3 sementes x 500 ns (md_500ns_parceiro_20261202.tar.gz)", "Enviar ao parceiro e conseguir o campo de força", "Pedir um teste de 5 ns para medir a velocidade na máquina dele",
   "Rodar as 12 simulações", "Análise de ocupância de S1, tempo de residência e dependência da pose inicial", "Reescrever as Seções 3.5-3.8 e o resumo com os números novos"]),
 "R1.4": ("Seção 2.5 (Δ não usado) contra Seção 3.6 / Fig. 6B (Δ no ranking)",
  "Conciliem a Seção 2.5 (Δ pareado não usado na seleção) com a Seção 3.6 e a Figura 6B (Δ pareado (E3) no ranking);",
  "Agradecemos. A diferença pareada não foi usada para selecionar os candidatos para a dinâmica molecular, mas foi incluída como uma das seis colunas do posto médio descritivo da Figura 6B. Esclarecemos isso na Seção 2.5 e na legenda da Figura 6B. [Alternativa: a Figura 6B foi refeita sem a coluna da diferença pareada.]",
  ["Inconsistência confirmada: posto médio do NGGRPDAP (L) = (2+13+2+10+10+3)/6 = 6,7 inclui o Δ", "Escolher a saída A (texto) ou B (refazer a Fig. 6B sem o Δ)", "Aplicar a frase na Seção 2.5 e na legenda da Fig. 6B"]),
 "R1.5": ("Mais controles embaralhados",
  "acrescentem mais controles embaralhados quando possível;",
  "[completar] Para os quatro candidatos finais, rodamos controles embaralhados adicionais nas simulações de 500 ns, com o mesmo protocolo (N por candidato). Na etapa de triagem, já eram usados três controles embaralhados por candidato.",
  ["Decidir quantos embaralhados por finalista (ideal 3; mínimo 1) e gerar as estruturas de partida", "Incluir em inputs/ e jobs.txt do pacote (hoje não estão)", "Rodar e analisar"]),
 "R1.6": ("445/461 contra 527/543",
  "esclareçam as contagens de sequências distintas versus pares sequência–alvo (445/461 vs. 527/543);",
  "As contagens 527 (L) e 543 (M) são pares sequência–alvo, porque as sequências foram desduplicadas dentro de cada espécie, não entre espécies; elas correspondem a 445 e 461 sequências distintas. Agora usamos 'pares sequência–alvo' onde quer que 527 e 543 apareçam e declaramos a correspondência na legenda da Figura 3.",
  ["A Seção 3.3 já explica pares sequência–alvo e 445/461 distintas", "Usar 'sequence-target pairs' no resumo, na Fig. 3 e na Tabela", "Repetir a correspondência na legenda da Fig. 3"]),
 "R1.7": ("12,2 contra -12,2; rótulos '0./0.4' cortados nas Figs. 5 e 7",
  "corrijam erros de digitação e de sinal (12,2 vs. −12,2 kcal mol⁻¹; rótulos '0./0.4' cortados nas Figuras 5 e 7).",
  "[confirmar depois da busca por valores sem sinal] Conferimos todos os valores e sinais: as energias livres de ligação são reportadas como números negativos em todo o texto (o valor mais negativo do conjunto em pH 8,2 é −12,2 kcal/mol). As Figuras 5–7 foram regeneradas com rótulos de eixo em formato fixo e sem legendas cortadas.",
  ["Texto: só '-12,2' (2 ocorrências, ambas com sinal)", "Procurar '12,2' sem sinal em tabelas e material suplementar", "Fig. 5C: legenda 'passes/fails' cortada", "Fig. 7A: rótulos NGGRPDAP/GGKPGEP sobrepostos",
   "Fig. 6A: 'ρ = -0.60' com hífen (usar o sinal de menos)", "Não reproduzi os rótulos '0./0.4'; refazer com formato fixo de casas decimais"]),
 "R2.1": ("Papel dos inibidores naturais pouco claro",
  "1. A relação entre os inibidores naturais de proteases e a estratégia de design proposta não está inteiramente clara. Os autores enfatizam os inibidores naturais como arcabouços moleculares para o design de peptídeos. Porém, esses inibidores parecem ter sido usados principalmente para identificar os subsítios catalíticos e calibrar o escore, enquanto os peptídeos foram gerados de novo com RFdiffusion e ProteinMPNN. Os autores devem esclarecer essa distinção e revisar o título, o resumo e a introdução de acordo.",
  "Concordamos e esclarecemos. Os inibidores naturais são usados de apenas duas maneiras: como fonte dos subsítios catalíticos transferidos para as proteases-alvo e como controles positivos para a calibração do escore. Seus arcabouços não foram usados para construir os peptídeos, que foram gerados de novo com RFdiffusion e ProteinMPNN. Acrescentamos essa declaração ao resumo e à introdução e revisamos o título (ver R1.1).",
  ["Frase no resumo (Methods)", "Parágrafo na introdução antes de 'Here, we hypothesize...'", "Título (junto com R1.1)"]),
 "R2.2": ("Por que o receptor foi redesenhado no ProteinMPNN",
  "2. Na Seção 2.3, os autores mencionam que o ProteinMPNN foi executado permitindo o redesenho da sequência do receptor, embora apenas as sequências de peptídeos resultantes tenham sido mantidas. Não entendo a justificativa dessa decisão, já que os peptídeos poderiam ser otimizados para resíduos do receptor que não existem nos alvos reais. Os autores devem justificar por que a sequência do receptor não foi mantida fixa.",
  "Na etapa generativa, o ProteinMPNN foi executado sobre o complexo do RFdiffusion sem fixar a cadeia do receptor; assim, as duas cadeias foram redesenhadas e só a cadeia do peptídeo foi mantida. Todos os candidatos foram depois redobrados com o Boltz-2 usando a sequência nativa do receptor, de modo que o redesenho do receptor não entra nos escores reportados. Como teste de sensibilidade, repetimos o desenho de sequências com o receptor fixo nos quatro esqueletos finais (500 sequências por esqueleto, contra 30 na rodada original). Com o receptor fixo, o ProteinMPNN não regenerou três dos quatro peptídeos finais (NGGRPDAP, GQNDS e GGKPGEP estiveram ausentes das 500 amostras) e regenerou o GGHSE em 241 de 500; as distribuições de aminoácidos por posição diferiram (distância de Jensen–Shannon média de 0,31 a 0,37). Redobramos com o Boltz-2, usando o receptor nativo, cada peptídeo final e as dez melhores sequências novas do seu esqueleto. Os peptídeos finais ficaram em 1º, 1º, 3º e 3º entre 11 pela confiança (NGGRPDAP, GQNDS, GGHSE, GGKPGEP) e em 2º, 1º, 5º e 1º pelo ipTM. As alternativas desenhadas com o receptor fixo pontuaram de forma comparável e, em dois esqueletos (GGHSE, GGKPGEP), algumas pontuaram mais que o peptídeo final. Como os peptídeos finais foram originalmente escolhidos por escore alto do Boltz-2 e as novas sequências pelo escore do ProteinMPNN, a comparação favorece os peptídeos finais, e as novas sequências não passaram pelo critério de clivagem. Concluímos que o redesenho do receptor mudou quais sequências foram amostradas, mas não o nível dos escores do Boltz-2: os peptídeos finais não parecem artefatos de resíduos do receptor ausentes dos alvos, mas também não são claramente os melhores.",
  ["Confirmado: FASTA original 'fixed_chains=[], designed_chains=[A,B]'; YAML do Boltz-2 com receptor nativo (conferido só no NGGRPDAP)", "Teste com receptor fixo rodado (cabeçalho novo: fixed_chains=['A']); atenção: 500 sequências no novo contra 30 no original",
   "Resultados do Boltz-2 prontos (data-sens-receptor-fixo/; 4 esqueletos x 11 sequências x 15 predições)", "Conferir o YAML dos outros 3 finalistas", "Frase nos Métodos 2.3 (onde está o ProteinMPNN) e tabela suplementar SZ"]),
 "R2.3a": ("O Boltz-2 reproduz os modos de ligação experimentais?",
  "3. Como existem estruturas experimentais de vários complexos inibidor natural–tripsina, os autores devem avaliar se o Boltz-2 reproduz os modos de ligação observados experimentalmente.",
  "Quatro dos sete complexos testados (2PTC, 1SFI, 1AVW, 1TAB) foram liberados antes do corte de treino do Boltz-2 e, portanto, provavelmente fazem parte dos dados de treino; três foram reproduzidos (DockQ 0,94–0,98), o que mostra recordação de modos de ligação conhecidos, enquanto o 1TAB não foi (DockQ 0,05). Em três complexos liberados depois, o modelo de maior ranking foi de qualidade média em dois (8UO7, 8WK1; DockQ 0,65 e 0,67) e incorreto em um (9CT1; DockQ 0,05), embora uma pose correta estivesse entre os seus 15 modelos (melhor DockQ 0,90). Por isso tratamos as poses do Boltz-2 como hipóteses a serem testadas por dinâmica molecular (Tabela Suplementar SX).",
  ["Análise feita: 7 complexos x 15 modelos (data-boltz-vs-crystal/results.csv)", "Tabela suplementar SX", "Verificar o corte de treino no artigo do Boltz-2 (2023-06-01 vem de fontes secundárias)",
   "Trocar 1AVU por 1AVW na análise de pose (1AVU = inibidor livre)", "Investigar o P1 'n/d' do 8WK1 e do 9CT1", "Colar o texto nos Métodos e na Discussão"]),
 "R2.3b": ("Por que confidence score e não ipTM",
  "Além disso, considerando o bom desempenho do ipTM na calibração, não está claro por que o escore de confiança global foi priorizado na seleção de candidatos, particularmente dada a grande diferença de tamanho entre os receptores e os peptídeos desenhados.",
  "O escore de confiança é 0,8 x pLDDT do complexo + 0,2 x ipTM (verificado em nossas saídas); portanto, é dominado pelo receptor, que é muito maior que o peptídeo. Por isso reordenamos todos os candidatos pelo ipTM usando as predições já existentes (Tabela Suplementar SY). Os dois escores são correlacionados (mediana, nas 16 combinações espécie–frente, do Spearman de cada combinação: 0,87 entre todos os candidatos resistentes; 0,69 entre os dez melhores por espécie), mas escolhem o mesmo candidato de topo em poucos casos (top-1 idêntico em 1 de 16 combinações espécie–frente na triagem e em 7 de 16 entre os dez melhores). Os quatro candidatos finais permanecem entre os cinco primeiros pelo ipTM nas frentes em que foram selecionados. O sinal da diferença pareada concordou em 87% dos candidatos (136 de 157). No benchmark de cristais (7 complexos), o modelo de maior ipTM foi melhor que o de maior confiança em dois casos (1TAB, DockQ 0,05 para 0,53, aceitável; 9CT1, 0,05 para 0,87, alta), semelhante em quatro (diferença de 0,02 ou menos) e pior em um (8UO7, 0,65 para 0,54); logo, o ipTM não é uniformemente superior, e o n é pequeno. Mantemos o ranking original e reportamos as duas métricas.",
  ["Reordenação feita (scripts/rerank_iptm.py; correcao/ranking_iptm/)", "ipTM 10/10 na calibração conferido na Tabela 2 (margem mínima 0,005, SKTI com S. frugiperda)", "Números recalculados a partir de outputs/rerank_iptm/summary.txt (medianas, 1/16 e 7/16, 157, 136, 123 contra 108) e de results.csv (DockQ por critério)", "Não citar a sobreposição top-10 da E2 (10/10 por construção)", "Tabela suplementar SY (usar os CSV)",
   "Decisão tomada: o ranking do manuscrito não muda; ipTM como análise de sensibilidade"]),
 "R2.4": ("MD de 10 ns insuficiente; réplicas, convergência, H-bonds, contatos, clusters, estruturas representativas",
  "4. Minha principal preocupação são as simulações de MD. Embora 10 ns possam ser aceitáveis para a triagem inicial de 48 complexos, considero esse tempo insuficiente para a caracterização dos candidatos finais. Isso é particularmente relevante porque os próprios autores observaram diferenças consideráveis entre réplicas e forte dependência da geometria inicial de ligação. Considerando que o estudo é inteiramente computacional e que apenas quatro peptídeos foram selecionados, sugiro fortemente simulações de MD mais longas (por exemplo, pelo menos 100 ns) com três réplicas independentes por condição e avaliação da convergência. Também deve ser feita uma análise mais detalhada das interações intermoleculares, incluindo ocupâncias de ligações de hidrogênio, contatos por resíduo e clusterização conformacional. Estruturas representativas obtidas das trajetórias devem ser apresentadas, em vez de mostrar apenas as predições iniciais do Boltz-2.",
  "[completar depois das simulações] Realizamos três réplicas independentes de 500 ns para cada um dos quatro candidatos e reportamos: RMSD do peptídeo e do complexo, distância âncora–Asp189, ocupância de S1 por bloco, convergência (análise por blocos e diferenças entre réplicas), ocupâncias de ligações de hidrogênio, mapas de contatos por resíduo e clusterização conformacional. A Figura 8 agora mostra as estruturas representativas dos principais clusters; as poses iniciais do Boltz-2 aparecem como painel secundário.",
  ["Pacote da MD pronto", "Rodar as 12 simulações (parceiro)", "scripts/postprocess_pbc.sh antes de qualquer RMSD", "Pacote de análise: RMSD, S1 por bloco, convergência, H-bonds, contatos, clusters, RMSF",
   "Fig. 8 nova com estruturas representativas (itálico nas espécies, ver m1)"]),
 "R2.5": ("MM-GBSA no ranking, 2 ns de calibração",
  "5. O MM-GBSA favoreceu os inibidores naturais frente aos controles embaralhados em apenas quatro de dez comparações. Ainda assim, essa métrica foi incorporada ao ranking final. Os autores devem justificar melhor essa decisão e considerar se a amostragem conformacional limitada na calibração (2 ns) influenciou esses resultados. Sugiro recalcular as energias de MM-GBSA a partir das simulações estendidas e avaliar sua convergência e a variabilidade entre réplicas. Os parâmetros computacionais também devem ser descritos com mais detalhe.",
  "[completar depois das simulações] Recalculamos o MM-GBSA nos últimos blocos de cada réplica de 500 ns e reportamos a convergência e a variabilidade entre réplicas; o modelo de Born generalizado, a força iônica, as constantes dielétricas, o número de quadros e o intervalo agora estão descritos nos Métodos. Como o MM-GBSA favoreceu os inibidores naturais em apenas 4 de 10 comparações e acompanha o tamanho da interface (rho de Spearman = −0,93), seu peso no ranking agregado foi reduzido [ou: ele é reportado, mas excluído do escore agregado].",
  ["Rodar gmx_MMPBSA nos 500 ns (trjconv -pbc mol -center antes; python 3.11)", "Decidir: reduzir o peso ou tirar o MM-GBSA do escore agregado", "Descrever os parâmetros nos Métodos", "Refazer a Fig. 6B se o escore mudar"]),
 "R2.6": ("Por que GORE1 e GORE2 não entraram como controles positivos",
  "6. A maioria dos inibidores naturais usados na calibração é consideravelmente maior que os peptídeos desenhados. Os autores mencionam na introdução peptídeos inibidores curtos caracterizados experimentalmente, como GORE1 e GORE2. Por que esses peptídeos não foram incluídos como controles positivos? Sua inclusão daria um benchmark mais representativo para a metodologia proposta.",
  "[completar] GORE1 e GORE2 foram acrescentados como controles positivos e rodados com o mesmo protocolo contra A. gemmatalis e S. frugiperda. Se o pipeline não os recuperar, reportaremos isso como limitação. Observe que os Ki medidos são específicos de cada espécie (A. gemmatalis: 0,49 e 0,10 mM; S. frugiperda: 1,41 e 0,49 mM) e não são intercambiáveis.",
  ["Obter/gerar as estruturas de partida de GORE1 e GORE2 (Boltz-2) para as 2 espécies", "Incluir no pacote da MD e rodar", "Conferir os Ki no corpus antes de citar (memória do projeto: 0,49/0,10 mM A. gemmatalis; 1,41/0,49 S. frugiperda)"]),
 "R2.7": ("Comparar com estudos de design de novo de peptídeos inibidores",
  "7. A Discussão deve incluir uma comparação mais abrangente com estudos anteriores que aplicaram estratégias de design de novo a peptídeos inibidores. Em particular, seria interessante comparar as características estruturais, os modos de ligação e as interações dos peptídeos propostos com os relatados em estudos semelhantes, especialmente os apoiados por validação experimental. Isso ajudaria a estabelecer a novidade e as limitações do presente trabalho.",
  "Acrescentamos à Discussão um parágrafo comparando nossa abordagem com estudos recentes de design de novo de ligantes e macrociclos que incluem validação experimental (Cao et al., 2022; Bennett et al., 2023; Bhardwaj et al., 2022; Pacesa et al., 2025; Rettie et al., 2025). Esses estudos mediram a ligação experimentalmente, enquanto o nosso não; alvos e tamanhos dos ligantes também diferem, de modo que suas taxas de sucesso não podem ser transferidas para os nossos candidatos. [Ajustar depois de ler os artigos.]",
  ["4 referências verificadas no Crossref (existem, com DOI e metadados); Rettie 2025 já está no manuscrito e não foi checada por mim", "Ler os 4 artigos e confirmar o que cada um validou experimentalmente", "Buscar estudos mais próximos (peptídeos desenhados contra proteases, com Ki)",
   "Escrever o parágrafo e inserir as referências; rodar o cruzamento citações x referências"]),
 "m1": ("Itálico nas espécies da Fig. 8",
  "1. Na Figura 8, os nomes científicos das espécies devem estar em itálico.",
  "Feito: os nomes das espécies estão em itálico nos títulos e na legenda da Figura 8 (refeita com estruturas representativas, ver R2.4).",
  ["Confirmado que estão sem itálico no R1", "Refazer a Fig. 8 com itálico nos títulos e na legenda"]),
 "m2": ("Justificar a protonação do N-terminal dos lineares em pH 10",
  "2. A protonação dos aminoterminais dos peptídeos lineares em pH 10,0 deve ser justificada.",
  "Os peptídeos lineares foram simulados com extremidades carregadas (NH3+ e COO−) nos dois pH. Em pH 10,0, o grupo α-amino (pKa médio de cerca de 7,7 em proteínas dobradas; Grimsley et al., 2009) estaria predominantemente neutro; assim, o N-terminal carregado é uma limitação das simulações de 10 ns dos peptídeos lineares nesse pH. Nas simulações de 500 ns, o N-terminal foi definido na forma neutra em pH 10,0.",
  ["Conferido nos build_report.json: nenhum linear de 10 ns teve N-terminal neutro; a Seção 2.6 diz NH3+ nos dois pH", "Decisão sua: manter N-terminal neutro nos 500 ns (responde ao revisor, quebra a comparação com os 10 ns) ou usar carregado",
   "Inserir Grimsley, Scholtz e Pace 2009 (doi 10.1002/pro.19, verificado) e a frase nos Métodos 2.6"]),
 "m3": ("Declarar a omissão de entropia no MM-GBSA nos Métodos",
  "3. A omissão das contribuições entrópicas nos cálculos de MM-GBSA deve ser declarada explicitamente na seção de Materiais e Métodos, particularmente considerando a comparação entre peptídeos lineares e cíclicos.",
  "Agora declaramos nos Métodos 2.6 que as energias livres do MM-GBSA e do PRODIGY não incluem a entropia conformacional do peptídeo, o que pode enviesar a comparação entre peptídeos lineares flexíveis e cíclicos; os valores são usados apenas como descritores relativos.",
  ["Confirmado: a entropia só aparece na Discussão no R1", "Colar a frase nos Métodos 2.6"]),
}
DEP = {"R1.3": "MD", "R1.5": "MD", "R1.2c": "MD (parte)", "R2.4": "MD", "R2.5": "MD", "R2.6": "MD", "R2.2": "teste em andamento", "R1.4": "sua decisão", "m2": "sua decisão", "R2.7": "leitura dos artigos"}

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for a in ("left_margin", "right_margin"): setattr(sec, a, Cm(1.8))
sec.top_margin = sec.bottom_margin = Cm(1.6)
st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")


def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement("w:shd")
    s.set(qn("w:val"), "clear"); s.set(qn("w:color"), "auto"); s.set(qn("w:fill"), color); tcPr.append(s)


def widths(table, ws):
    table.autofit = False
    for row in table.rows:
        for c, w in zip(row.cells, ws): c.width = Cm(w)


def para(cell, text, bold=False, italic=False, size=None, color=None):
    p = cell.paragraphs[0] if not cell.paragraphs[0].text and len(cell.paragraphs) == 1 else cell.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = RGBColor.from_string(color)
    p.paragraph_format.space_after = Pt(2)


t = doc.add_paragraph(); r = t.add_run("Checklist de resposta aos revisores (versão final em português, auditada)"); r.bold = True; r.font.size = Pt(18)
doc.add_paragraph("Manuscrito Frontiers 2051827 (major revision). Para cada item: pergunta do revisor em texto literal (inglês) e tradução livre; resposta proposta em português; tarefas como lista de verificação.")
p = doc.add_paragraph(); p.add_run("Legenda das caixas: ").bold = True
p.add_run(f"{D} feito e verificado   {P} parcial   {N} pendente.  ")
p.add_run("Estado verificado em 02/12/2026 contra 2051827_Manuscript - R1.docx e contra o .odt de trabalho de 02/11 (nenhum dos dois já traz as respostas).").italic = True
p = doc.add_paragraph(); p.add_run("Atenção: ").bold = True
p.add_run("(1) A carta ao periódico deve ir em inglês; use a versão EN (Checklist_Revisores_Eulalio.docx). Esta versão em português serve para leitura e conferência. (2) As respostas estão redigidas para valer depois que a alteração correspondente for aplicada no manuscrito; os trechos entre [colchetes] dependem de resultados que ainda não existem (MD de 500 ns e resultado do teste 2.2). Nada aqui deve ir à carta antes disso. (3) As traduções das perguntas dos revisores são livres; o texto oficial é o original em inglês.")

doc.add_heading("Auditoria (02/12/2026)", level=2)
ta = doc.add_table(rows=1, cols=3); ta.style = "Light Grid Accent 1"
for c, h in zip(ta.rows[0].cells, ["Afirmação", "Como foi checada", "Resultado"]):
    c.text = ""; para(c, h, bold=True, size=9)
for a_, b_, c_ in AUD:
    r_ = ta.add_row().cells
    for c, tx in zip(r_, (a_, b_, c_)):
        c.text = ""; para(c, tx, size=9, bold=(tx.isupper()))
widths(ta, [7.2, 7.2, 2.8])

doc.add_heading("Resumo", level=2)
tb = doc.add_table(rows=1, cols=4); tb.style = "Light Grid Accent 1"
for c, h in zip(tb.rows[0].cells, ["Item", "Questionamento", "Estado", "Depende de"]):
    c.text = ""; para(c, h, bold=True, size=9)
for iid, _t, state, *_ in I:
    row = tb.add_row().cells
    for c, tx, kw in ((row[0], iid, dict(bold=True, size=9)), (row[1], PT[iid][0], dict(size=9)), (row[2], state, dict(size=11)), (row[3], DEP.get(iid, "texto/figura"), dict(size=9))):
        c.text = ""; para(c, tx, **kw)
widths(tb, [1.6, 9.2, 1.6, 4.8])

for iid, _title, state, _resp, tasks, ev in I:
    title, q_pt, resp_pt, tasks_pt = PT[iid]
    assert len(tasks_pt) == len(tasks), (iid, len(tasks_pt), len(tasks))
    doc.add_paragraph()
    tb = doc.add_table(rows=6, cols=2); tb.style = "Table Grid"
    h = tb.rows[0].cells; m = h[0].merge(h[1]); m.text = ""
    para(m, f"{state}  {iid}: {title}", bold=True, size=11, color="FFFFFF"); shade(m, "1F4E79")
    for k, (lab, txt, it) in enumerate([("Revisor (literal, EN)", Q[iid], True), ("Tradução livre (PT)", q_pt, False), ("Resposta proposta (PT)", resp_pt, False)], start=1):
        a, b = tb.rows[k].cells; a.text = ""; b.text = ""
        para(a, lab, bold=True, size=9); shade(a, "DEEAF6"); para(b, txt, italic=it, size=9.5)
    a, b = tb.rows[4].cells; a.text = ""; b.text = ""
    para(a, "Tarefas", bold=True, size=9); shade(a, "DEEAF6")
    for (box, _o), tx in zip(tasks, tasks_pt): para(b, f"{box}  {tx}", size=9.5)
    a, b = tb.rows[5].cells; a.text = ""; b.text = ""
    para(a, "Evidência / arquivo", bold=True, size=9); shade(a, "DEEAF6"); para(b, ev, size=9)
    widths(tb, [3.2, 14.0])

out = ROOT / "Checklist_Revisores_Eulalio_PT_FINAL.docx"
try:
    doc.save(out)
except PermissionError:   # arquivo aberto no Word: salva ao lado, sem forcar
    out = out.with_name(out.stem + "_atualizado.docx"); doc.save(out)
print("ok", out, len(I), "itens")
