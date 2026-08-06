
# biblioteca para conexão direta com modelos do hugging via API, nativa (boa para agentes simples)
from huggingface_hub import InferenceClient

from dotenv import load_dotenv



def gerador(texto):
    cliente = InferenceClient(model = "meta-llama/Llama-3.2-3B-Instruct")
    resposta = cliente.text_generation(texto)  
    return resposta  # resposta ja vem por padrão como texto 