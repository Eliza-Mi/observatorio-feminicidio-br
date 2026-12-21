# Registro de Decisões do Projeto

## Ambiente e Ferramentas

**Python 3.12**
Usei o Python 3.12 em vez do 3.14 que já tinha instalado, porque ferramentas como o dbt demoram a dar suporte a versões novas. É sempre bom escolher uma versão estável.

**Ambiente conda em vez de venv**
Escolhi o conda porque já tenho o Anaconda instalado e o venv no PowerShell costuma dar erro de permissão na ativação. O ambiente isola as bibliotecas deste projeto das de outros projetos.

**Não usar o terminal como administrador**
Eu estava abrindo o PowerShell como administrador. Dessa forma, as atualizações do VS Code ficam bloqueadas e os arquivos podem ser criados com permissões erradas.

## Organização e Git

**Arquitetura medalhão (bronze → prata → ouro)**
O bronze guarda o dado bruto, sem alterações. Caso eu erre na limpeza, posso reprocessar sem baixar tudo de novo, e dá para rastrear de onde veio cada número.

**Dados fora do GitHub**
Os arquivos são grandes e o dado já existe na fonte oficial. O que eu versiono é o código que baixa e transforma, então qualquer pessoa consegue reproduzir o pipeline.

**Arquivos .gitkeep**
Criei arquivos .gitkeep para preservar a estrutura de pastas para quem quiser clonar o projeto. Isso é necessário porque o Git ignora pastas vazias.

**Branch main e Conventional Commits**
O branch main segue o padrão atual do mercado. Os prefixos (feat, fix, docs, chore) deixam o histórico legível.

## Decisões sobre os Dados

**População: Censo 2022 (IBGE, tabela 9514)**
Como primeira fonte de população usei o Censo 2022, tabela 9514 do IBGE, por ser a mais confiável e simples para aprender o fluxo de ingestão.
*Limitação:* só tem o ano de 2022. Para taxas de vários anos, vou precisar de estimativas anuais por sexo (DATASUS).

**Como identificar feminicídio nos dados de mortalidade**
A certidão de óbito não diz se foi crime de gênero. Por isso, o caminho é usar os CIDs de morte de mulheres por agressão (CID-10 X85 a Y09) e separar as que aconteceram em casa. O feminicídio tipificado pela polícia vem do Fórum Brasileiro de Segurança Pública, mas só por estado.
*Limitação:* a separação por local não é perfeita. Feminicídios fora de casa ficam de fora (por exemplo, quando um ex-companheiro persegue a vítima na rua), e nem toda morte em casa é crime de gênero. Por isso trato esse número como uma aproximação, não como o total real.

**Taxa por 100 mil mulheres**
Defini a taxa por 100 mil mulheres para que as comparações sejam justas entre lugares de tamanhos diferentes. O número absoluto só mostra onde mora mais gente.

## Escopo e Ética

**Projeto em fases**
O projeto está dividido em fases, com versões pequenas e completas. Isso é melhor do que uma arquitetura enorme pela metade. A análise de discurso (NLP) fica para a fase 2.

**Somente análises agregadas**
As análises serão agregadas, sem modelos que tentem prever vítimas ou agressores individuais. Isso é eticamente problemático e tecnicamente frágil.

## Perguntas em Aberto

- As delegacias da mulher ficam em cidades maiores, que também registram melhor. Como separar "mais violência" de "mais registro"?
- Como deixar claro que os números são um piso, e não o total real?
- A lei do feminicídio (2015) mudou a forma de registrar os casos. Como isso aparece nos dados ao longo do tempo?
- Como o discurso misógino nas redes (incluindo movimentos redpill) evoluiu ao longo do tempo, e quais temas aparecem mais? *(Fase 2, NLP. Os dados podem mostrar tendências, mas não provam que esse discurso causa o aumento da violência.)*
- A hierarquia de gênero é a lente teórica do projeto, para explicar por que o feminicídio existe. É possível relacionar indicadores de desigualdade, como a diferença salarial entre homens e mulheres, às taxas por estado?
