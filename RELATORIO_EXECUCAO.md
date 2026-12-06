# RELATÓRIO DE EXECUÇÃO
EVOLUÇÃO POR NÍVEL
Nível Básico
O nível básico iniciou-se com a procura de uma idéia inicial de projeto que fosse simples o bastante, mas que contemplasse os requisitos básicos.

A idéia então escolhida para desenvolvimento foi uma tarefa nova que era anteriormente realizada manualmente por outro funcionário da empresa, de organização de laudos de fertilidades do solo que são enviados por 2 laboratórios, onde cada laboratório emite os laudos em pdf mas com um formato diferente e nomenclatura sequencial, sendo necessário identificar o código da amostra e separar os arquivos, renomeando com o código da amostra para para facilitar a localização dos mesmos quando necessário.

O projeto iniciou-se com o estudo do uso de LLM com Python, possibilidades e formas de conexão. Uma vez consolidada uma base teórica, iniciou-se o desenvolvimento prático em Python.

Um primeiro script com as funções básicas foi desenvolvido para validar a funcionalidade, cujo objetivo era ler um laudo em pdf o qual era enviado à LLM, pedindo para localizar o código em meio ao texto de cada página do laudo, e o retorno foi utilizado para separação das páginas em um novo arquivo e renomeando com o código da amostra.

Os primeiros testes retornaram de tudo menos o que era necessário. A LLM foi trocada por um modelo mais atual, algumas opções de configuração do modelo foram realizados, restringindo respostas longas e focando apenas no código que deveria ser extraido, o prompt foi ajustado algumas vezes adicionando restrições e regras até finalmente retornar o código pedido corretamente.

Nível Intermediário
O código foi reorganizado, definindo funções e adicionando loops para leitura sequencial de outros laudos em uma mesma pasta.

Possibilidades de retorno de erros foram identificadas dentro do código e tratadas de diferentes formas, desde retorno de mensagem para verificações externas, assim como sugestão de utilização de configurações padrão procurando evitar a quebra da aplicação.

Nível Avançado
Os ajustes de configurações da LLM como limite de tokens e temperatura foram realizados desde o nível básico visando o retorno adequado da resposta da LLM necessária. Da mesma forma, foi realizado o ajuste da quantidade de caracteres enviados a LLM para análise, visando evitar timeout e aumentando a eficiência em localização do código pela LLM.

Como o projeto foi idealizado para execução de forma local, não foram utilizadas chaves, credenciais ou conteúdo sensível desnecessário.

Os testes de lógica para validação de entrada, preparação da solicitação, carregamento da configuração, tratamento da resposta e tratamentos de erros forma realizados nos níveis básico e intermediário, conforme os mesmos eram implementados.

A versão final foi validada em um ambiente limpo (novo) realizando um "git clone". Não houve problemas durante a validação quando os pré-requisitos foram seguidos conforme o README.


DECISÕES PRINCIPAIS
1. Forma de conexão a LLM:
A princípio pensou-se na utilização da LLM institucional fornecida, no entanto, como se trata de documentos empresariais, optei por utilizar uma LLM local rodando em Ollama para evitar exposição de dados.

2. Modelo de LLM a ser utilizado:
Como a princípio utilizaria a LLM institucional (Devel) rodando Qwen, na LLM local, optei igualmente pelo Qwen, em uma versão mais leve, que pudesse rodar em meu computador sem ocupar muito espaço. Além disso, caso precisasse migrar de volta para a LLM institucional, teria menos problemas.

3. Troca de ambiente e LLM após primeiros testes
A princípio, iniciei o desenvolvimento em tablet android, via termux, pois estava em viagem e não queria levar o computador. Então optei por um modelo do Qwen, bem pequeno e mais antigo, que rodasse no tablet. Nos primeiros testes o modelo identificava qualquer coisa, menos o que era necessário e tomava muito tempo. Após mais estudo e retornando de viagem, decidi migrar pro computador e utilizar um modelo um pouco mais novo mas ainda enxuto. Realizei alguns ajustes no prompt enviado a LLM e passei a obter melhores resultados.


TESTES E RESULTADOS
TESTE                      | ENTRADA OU SITUAÇÃO        | RESULTADO ESPERADO        | RESULTADO OBTIDO
-------------------------------------------------------------------------------------------------------------------
Funcionamento da lógica de | laudo em pdf com 1 página  | leitura e print do texto  | print do texto retornado
leitura do texto do pdf    |                            | do pdf de entrada         | com sucesso
                           |                            |                           |
Funcionamento do Envio do  | texto extraido do pdf      | código da amostra de solo | texto aleatório
texto para a LLM (1)       |                            |                           |
                           |                            |                           |
Funcionamento do Envio do  | ajuste do prompt adicionan-| código da amostra de solo | código da amostra de solo
texto para a LLM (2)       | do regras e reforçando o   |                           | mas o retorno da LLM ainda
                           | o objetivo                 |                           | muito demorado
                           |                            |                           |
Funcionamento do Envio do  | corte do texto para 500    | código da amostra de solo | código da amostra de solo
texto para a LLM (3)       | caracteres                 |                           | com maior agilidade
                           |                            |                           | 
Implementação de loops e   | ajuste para consumir os    | código de cada pagina de  | separação dos laudos 
Tratamento de erros        | arquivos pdf de uma pasta  | cada arquivo pdf, após    | individualmente e identi-
                           | e criação de variável de   | configuração das infos de | ficação com o código das
                           | ambiente com infos do      | pasta e endereço ollama   | amostras de solo.
                           | usuario com tratamento de  | e modelo de LLM informada |
                           | erros                      | pelo usuário


FALHAS E LIMITAÇÕES
Quando pesquisado qual biblioteca utilizar para extração do texto dos arquivos pdf, deparei com informações de que algumas bibliotecas não possuem suporte para extração de texto, quando os textos são salvos como imagem nas páginas do pdf. Essa limitação não chegou a causar problema visto que ao verificar os textos dos laudos, todos apresentavam texto extraível pela biblioteca, optando assim pela biblioteca mais simples.

Outra dificuldade encontrada foi quanto ao uso de LLM local no Android (termux). Por se tratar de hardware com pouca capacidade de memória e processamento, é necessário o uso de modelos de LLM pequenos e mais antigos, que não retornavam respostas satisfatórias nos testes iniciais. O problema foi contornado migrando para um computador (windows/vscode) com um modelo um pouco maior e mais atual.


USO DE IA NO DESENVOLVIMENTO
Foi utilizada IA (Gemini) no auxílio de identificações de erro de código (localizar falhas de lógica e erros de digitação), as respostas foram verificadas utilizando as correções sugeridas nas respostas e executando novamente o script para conferencia da correção.

Também foi utilizada como ferramenta de estudo no uso de LLM com Python, sendo as informações apresentadas comparadas com informações de sites internet.

REFLEXÃO FINAL
Nunca havia pensado na possibilidade do uso de uma LLM com interface através do Python e esse primeiro projeto me mostrou ser algo possível, e me mostrou como posso fazer. 

Ainda, como sempre utilizei o Python como ferramenta para auxiliar em minha rotina profissional, os desafios do nível intermediário e avançado me fizeram pensar em possibilidades de tratamento de erros que podem ser gerados no decorrer da execução dos scripts.

Outro ponto que não tinha o costume de utilização é a ferramenta do git/github, algo que preciso me aprimorar no uso ainda.
