
# ----------------------------- MODELO DE IA DEFINIDO PARA RECEBER TEXTO E RESUMIR -----------------------------------------------------


from huggingface_hub import InferenceClient

from dotenv import load_dotenv

load_dotenv()

# função que será chamada no script interface para resumir o texto
def resumir_texto(texto):
    cliente = InferenceClient()
    resposta= cliente.summarization(texto, model= "facebook/bart-large-cnn")
    return resposta.summary_text   # Summary_text seleciona apenas o item de texto da resposta que vem como dicionario  

