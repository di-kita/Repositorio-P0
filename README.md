# Capacitação em Agentes de IA: P0 - Primeiro fluxo com LLM

O Projeto proposto nesse primeiro Repositório atende a necessidade pontual de identificação e separação de laudos de fertilidade de solo em arquivos PDF emitido por diferentes laboratórios com o auxilio de um LLM local.

JUSTIFICATIVA:
Atualmente, os laudos em PDF gerados por diferentes laboratórios com formatações diferentes e nomenclatura sequencial, são enviados por email onde, através do PowerAutomate, são salvos em uma pasta na nuvem para identificação do laudo conforme área de origem da amostra de solo e separação do arquivo de acordo com a identificação presente no texto do laudo, nomeando cada laudo com o código da área de origem. Este procedimento é realizado manualmente devido a falta de um padrão único entre os laboratórios estando ao encargo do analista, separar as páginas do PDF, abrir cada PDF, identificar o código da área de origem da amostra, copiar o código e renomear o arquivo.

A proposta de automação deste processo é utilizar um LLM para extração do código da área de origem da amostra dentro do texto dos laudos e retorno ao Python para realizar a separação das páginas e renomear os arquivos separados.

FUNCIONAMENTO DA SOLUÇÃO:
Para o desenvolvimento do proposto, ao executar o script em Python, o arquivo PDF deve ser lido, página à página. Parte do texto extraído é enviado a LLM local que por sua vez rastreia a identificação do laudo, que possui um padrão esperado, e retorna à aplicação em Python para conclusão da tarefa (separar e renomear os arquivos). 

LIMITAÇÃO:
É importante considerar que para a leitura do arquivo PDF é necessário que os textos não estejam em formato de imagem visto que a biblioteca utilizada para leitura do arquivo PDF não considera os texto de imagens.

PRÉ-REQUISITOS, INSTALAÇÃO, CONFIGURAÇÃO E EXECUÇÃO:
Por se tratar de laudos laboratoriais (documentação que a empresa evita expor à um ambiente externo), a solução foi desenvolvida para utilizar um LLM local. Para isso, é necessário a instalação do Ollama e uma LLM de sua preferência (os testes foram realizados com êxito utilizando o qwen2.5:3b) e possuir uma versão do Python 3.13 ou superior instalada.

Os arquivos "separa_laudo.py" e "requirements.txt" devem ser salvos em pasta de sua preferência.

Crie um ambiente virtual do python (venv) na pasta onde os arquivos foram salvos e execute "pip install -r requirements.txt" para instalação das bibliotecas utilizadas na aplicação.

Tenha de fácil acesso o caminho das pastas onde os laudos em PDF provindos dos laboratórios foram salvos, o caminho da pasta na qual os laudos separados pela aplicação serão salvos, o endereço local onde o Ollama responde (por padrão http://127.0.0.1:11434) e o modelo de LLM instalado no Ollama (ex: qwen2.5:3b), pois estas informações deverão ser informadas durante a primeira execução para configuração do arquivo ".env" (modelo de arquivo ".env" que será criado pela aplicação pode ser consultado em ".env.example" neste repositório). 

As informações inseridas durante a primeira execução permanecerão salvas na variável de ambiente ".env" até a remoção do arquivo da pasta. Caso seja necessário modificar alguma informação de configuração (caminhos dos arquivos, endereço do Ollama ou LLM instalada), remova ou exclua o arquivo ".env" e excute novamente a aplicação para informar os dados de configuração novamente.

EXEMPLOS DE ENTRADA E SAÍDA
Na pasta "Laudos" deste repositório há 3 exemplos de arquivos de laudos em PDF de 2 laboratórios diferentes e com 3 padrões de código da área de origem da amostra de solo possíveis no padrão de identificação da empresa. O exemplo do LAB_A possui dois laudos de áreas diferentes dentro do mesmo arquivo PDF.

Após execução da aplicação, na pasta "Laudos_Separados" deste repositório, encontra-se os laudos devidamente identificados e separados unitariamente.

EXECUÇÃO DOS TESTES
Testes iniciais utilizando LLMs mais antigas e de tamanho menores não apresentaram bom funcionamento, com o modelo por vez identificando corretamente o código requisitado, mas podendo ainda alucinar (apresentando códigos inexistentes) ou retornando como "NAO_ENCONTRADO" conforme a instrução enviada à ferramenta. Ainda, em testes iniciais, a resposta do modelo tomava muito tempo, por vez estourando o timeout estipulado) 

Após ajustes, com a utilização de um modelo um pouco mais atual, a redução da temperatura para 0.0 (reduzindo a alucinação) e redução do número máximo de tokens (num_predict) para 10. Ainda, foi configurado para o texto de cada página enviada à LLM fosse cortado em apenas 500 caracteres. Essas alterações resultaram em uma resposta da LLM mais precisa e ágil.

LIMITAÇÕES CONHECIDAS
Os testes realizados com exemplos dos 2 laboratórios, número de páginas diferentes e 3 formatos de código foram satisfatórios. No entanto, é valido ressaltar que modelos de LLM podem apresentar falhas e os resultados necessitam de verificação e ajustes periódicos.

Para identificação de códigos com padrões diferentes, é necessário adaptar o prompt (pedido realizado à IA), estando por conta do usuário os devidos testes.

No demais, como mencionado anteriormente, os textos presentes no arquivo PDF não podem estar em formato de imagem pois a biblioteca que os lê para enviar à LLM não é capaz de extrair o texto das imagens.

LINK DO VÍDEO
https://youtu.be/jmP4JWo9ed4
