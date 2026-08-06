
from huggingface_hub import InferenceClient

from dotenv import load_dotenv


def completar_chat(mensagens): 
    cliente = InferenceClient(model = "meta-llama/Llama-3.2-3B-Instruct")


    resposta = cliente.chat_completion(mensagens) # recebe uma lista de dicionario como parametro da mensagem para o modelo
                    # ação que modelo terá


    # com isso vou receber um diciconario com varios parametros, preciso escolher oque contem somente minha resposta desejada
    resposta_ia = resposta.choices[0] # pegando primeiro intem da lista "choice" que contem uma lista com resposta total

    # aqui estou pegando dentro do primeiro item o parametro "message" que contem detro dele os parametros "role" e "content" da resposta exatamente oque nos interessa
    role_resposta = resposta_ia.message.role   
    content_resposta = resposta_ia.message.content

    resposta_final = {"role": role_resposta, "content": content_resposta} # filtrando resposta desejada 
    mensagens.append(resposta_final) # continunando conversa (atualizando chat com a resposta)
    return mensagens


