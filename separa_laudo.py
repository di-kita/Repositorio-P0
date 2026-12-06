# Importação das bibliotecas
import logging
import os
import re
import requests
from pypdf import PdfReader, PdfWriter
from pathlib import Path
from  dotenv import load_dotenv
 
logging.getLogger("pypdf").setLevel(logging.ERROR)



# Declaração de Funções:

# Função para verificação de caminho das pastas
def pasta_valida(entrada: str) -> bool:
    #Verifica se é uma string e não está vazia ou só com espaços
    if not isinstance(entrada, str) or not entrada.strip():
        return False

    try: # Tenta converter e verificar se é um diretório
        caminho = Path(entrada.strip())
        return caminho.is_dir()
    except (OSError, ValueError): # Em caso de erros de caracteres inválidos, nomes longos demais, etc.
        return False


# Função que envia as instruções (prompt) e o texto da página do laudo para a LLM identificar o código do laudo
def identificar_codigo(texto):
    prompt = f"""Sua tarefa é varrer TODO o texto abaixo e localizar a sequência desejada, mesmo que ela esteja no meio de uma frase, dentro de uma tabela ou junto de outras palavras.
    
    A sequência segue obrigatoriamente um destes três formatos:
    Formato 1: "2 letras maiúsculas" + "_" + "3 números" (Exemplo: XY_123)
    Formato 2: "3 letras maiúsculas" + "_" + "3 números" (Exemplo: XYZ_123)
    Formato 3: "3 letras maiúsculas" + "_" + "4 números" (Exemplo: XYZ_0123)
    
    Regras:
    1. Leia cada linha com atenção, procurando o caractere "_" cercado por letras maiúsculas à esquerda e 3 ou 4 dígitos numéricos à direita.
    2. A sequência pode estar isolada em uma linha ou no meio de uma frase/tabela junto com outras palavras.
    3. Copie EXATAMENTE a sequência que aparece escrita no texto. NUNCA invente sequência ou utilize a sequência do exemplo fictício acima.
    4. Responda APENAS com a sequência encontrada, sem frases ou explicações.
    5. Somente no caso de não encontrar uma sequência em nenhum dos 3 formatos em todo o texto, responda NAO_ENCONTRADO.
    
    Texto:
    {texto}
    """
    
    resposta = requests.post(f"{SERVER}/api/generate",
                             json={"model": MODELO,
                                   "prompt": prompt,
                                   "stream": False,
                                   "think": False,
                                   "options": {"temperature": 0.0,
                                               "num_predict": 10}

                                  },
                             timeout=300
                            )
    
    return resposta.json()["response"].strip()


# Função para remove quebras de linha caso o modelo envie texto extra e limpa caracteres inválidos
def limpar_nome(codigo):
    codigo = codigo.splitlines()[0].strip()
    return re.sub(r'[\\/:*?"<>|]', "_", codigo)


# ------------------------------------------------------------------------------------------------------------
# Inicio do script
print('Iniciando o tratamento de laudos laboratoriais em PDF...')

# Tratamento das configurações de ambiente (Caminho dos arquivos de entrada e pasta de saída, especificação do modelo de LLM)

# Verifica a existência de um arquivo .env e cria um se ausente, de acordo com as informações do usuário
load_dotenv()
var_amb = Path(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

if not var_amb.is_file():

    print("Verifiquei que não há um arquivo com as informações básicas de configuração. Vamos criar um?")
    
    try: # Configuração das informações do usuário, necessárias para funcionamento do script
                
        # Indicação da pasta onde se encontram os laudos a serem processados
        pasta_laudos = ""
        while pasta_laudos == "":
            pasta_laudos = input(r"Por favor, digite o caminho da pasta onde se encontram os LAUDOS RECEBIDOS (Ex: C:\Documentos\Laudos): ").strip()
            if pasta_valida(pasta_laudos):
                print("Caminho da pasta de LAUDOS RECEBIDOS verificado.")
                
            else:
                print("O caminho da pasta de LAUDOS RECEBIDOS não existe. Favor informar o caminho correto")
                pasta_laudos = ""

        # Indicação da pasta onde os laudos processados serão salvos
        pasta_saida = ""
        while pasta_saida == "":
            pasta_saida = input(r"Por favor, digite o caminho da pasta onde os LAUDOS SEPARADOS e renomeados serão salvos (Ex: C:\Documentos\Laudos_Separados): ").strip()
            if pasta_valida(pasta_saida):
                print("Caminho da pasta de LAUDOS SEPARADOS verificado.")
            else:
                criar_pasta = input("O caminho da pasta de LAUDOS SEPARADOS ainda não existe. Gostaria que a pasta seja criada no caminho especificado? [S/N] ").strip()
                if criar_pasta in ("S", "s", "Sim", "sim"):
                    try:
                        os.makedirs(pasta_saida, exist_ok=True) # Cria a pasta de saída automaticamente caso ela ainda não exista
                    except (OSError, ValueError) as erro:
                        print(f"Não foi possível criar o caminho: {erro}")
                        pasta_saida = ""
                else:
                    print("Favor informar um caminho da pasta de LAUDOS SEPARADOS válido")
                    pasta_saida = ""
        
        # Indicação do endereço do servidor Ollama, caso o usuário pressione Enter sem digitar um endereço, será considerado o endereço padrão
        servidor = input(r"Por favor, digite o endereço do servidor Ollama (Ex: http://127.0.0.1:11434), ou Enter para endereço padrão: ").strip()
        if servidor == "": 
            servidor = r'http://127.0.0.1:11434'
        
        # Verificação se o servidor Ollama está respondendo no endereço indicado e verificando os modelos instalados
        try:
            print("Verificando o status do servidor Ollama no endereço informado...")
            response = requests.get(f"{servidor}/api/tags", timeout=10)
            response.raise_for_status()
            print("Ok! O servidor Ollama respondeu...")

        # Caso ocorra um erro de conexão ao servidor Ollama, retorna a mensagem pedindo para verificar se o servidor está rodando
        except requests.exceptions.ConnectionError:
            print("Erro: Não foi possível conectar ao Ollama. Verifique se o Ollama está rodando e tente novamente.")
            exit
        
        # Caso ocorra um erro de Timeout do servidor Ollama, retorna a mensagem pedindo par reiniciar o servidor Ollama
        except requests.exceptions.Timeout:
            print("Erro: A requisição de verificação ao Ollama demorou muito para responder (timeout), reinicie o servidor Ollama e tente novamente.")
            exit
        
        # Caso ocorra outro tipo de erro durante a requisição ao servidor Ollama, retorna a mensagem com o tipo de erro ocorrido
        except requests.exceptions.RequestException as erro:
            print(f"Erro ocorrido durante a requisição de verificação: {erro}")
            exit

        modelo_ia = input(r"Por favor, digite o modelo de linguagem (LLM) instalado no Ollama (Ex: qwen2.5:3b) ou Enter para optar pelo primeiro modelo na lista do Ollama: ").strip()
        if modelo_ia == "":
            try: 
                modelos = response.json().get("models", [])
                modelo_ia = modelos[0]["name"]
                print(f"O modelo de LLM que será utilizado será o {modelo_ia}")
            except:
                print("Não foi identificado um modelo de LLM instalado no Ollama.")
                exit

        # Salva um arquivo .env
        conteudo = (
            f"PASTA_ENTRADA='{pasta_laudos}'\n"
            f"PASTA_SAIDA='{pasta_saida}'\n"
            f"SERVER='{servidor}'\n"
            f"MODELO={modelo_ia}"
            )
        with open(var_amb, "w", encoding="utf-8") as arquivo_env:
            arquivo_env.write(conteudo)
        print("A arquivo com as informações básicas de configuração foi criado com sucesso")

        # Carrega as informações nas variáveis
        PASTA_ENTRADA = str(os.getenv("PASTA_ENTRADA"))
        PASTA_SAIDA = str(os.getenv("PASTA_SAIDA"))
        SERVER = str(os.getenv("SERVER"))
        MODELO = str(os.getenv("MODELO"))

    except Exception as err:
        print(f'Não foi possível criar o arquivo com as informações básicas de configuração: {err}')

else:
    
    PASTA_ENTRADA = str(os.getenv("PASTA_ENTRADA")) #r"D:\Arquivos PY\Repositorio-P0\Laudos"
    PASTA_SAIDA = str(os.getenv("PASTA_SAIDA")) #r"D:\Arquivos PY\Repositorio-P0\Laudos_Separados"
    SERVER = str(os.getenv("SERVER")) #r"http://127.0.0.1:11434"
    MODELO = str(os.getenv("MODELO")) #"qwen2.5:3b"
    print(f"As configurações de ambiente atuais são:\n- Pasta com os laudos a serem processados: {PASTA_ENTRADA}\n- Pasta onde os laudos processados serão salvos: {PASTA_SAIDA}\n- Endereço do servidor Ollama: {SERVER}\n- Modelo LLM: {MODELO}")




 
# Lê os Laudos em PDF

for caminho, dir, laudos in os.walk(PASTA_ENTRADA):
    if not laudos:
        print("A pasta de laudos a serem processados está vazia. Por favor, verificar.")
    else:
        for ARQUIVO in laudos:
            if ARQUIVO.endswith('.pdf'):
                print()
                print(f"Realizando a análise do arquivo: {ARQUIVO}")
                reader = PdfReader(os.path.join(caminho,ARQUIVO))
                laudos = {}
                codigo_atual = None
                
                
                for numero_pagina, pagina in enumerate(reader.pages):

                    # Extração da parte inicial do texto de cada página (500 caracteres)
                    texto = pagina.extract_text() or ""
                    texto = texto[:500] # Para limitar o texto que será analizado pela IA
                    print(f"Página {numero_pagina + 1} enviada ao modelo {MODELO}")

                    # Envio do texto à LLM
                    codigo = identificar_codigo(texto)

                    print(f"Página {numero_pagina + 1}: Laudo do Módulo {codigo}")

                    # Se encontrou um código, considera que a página pertence a esse laudo.
                    if codigo != "NAO_ENCONTRADO":
                        codigo_atual = limpar_nome(codigo)
                    
                    # Se não encontrou código ou encontrou o mesmo código anterior, considera continuação do laudo anterior.
                    if codigo_atual is not None:
                        if codigo_atual not in laudos:
                            laudos[codigo_atual] = []
                        laudos[codigo_atual].append(numero_pagina)
                
                
                # Criação dos PDFs individuais
                for codigo, paginas in laudos.items():
                    
                    writer = PdfWriter()
                    
                    for numero_pagina in paginas:
                        writer.add_page(reader.pages[numero_pagina])
                    
                    nome_arquivo = os.path.join(PASTA_SAIDA, f"{codigo.upper()}.pdf")
                    
                    with open(nome_arquivo, "wb") as arquivo_saida:
                        writer.write(arquivo_saida)
                    
                    print(f"Salvo: {nome_arquivo}")
    
    
print("\nProcessamento concluído.")