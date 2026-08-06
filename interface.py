
# --------------------------------- CRIAREMOS AQUI A INTERFACE PARA NOSSO PEQUENO CHAT MENSSAGEM -----------------------------------------------------


#  biblioteca para criar interface do chat na web 
import streamlit as st 

from sumarization import resumir_texto
from gerador_texto import gerador
from chat_menssagens import completar_chat



# --------- usaremos uma estrutura de funções para montar a interface ---------------------


#------------------------- funções para cada opção escolhida ------------------------------------------------

def gerar_texto(prompt):
    st.markdown("##### peça para o sistema gerar um texto para você")
    
    if prompt: # se existir conteudo
        texto_resposta = gerador(prompt) # vai chamar minha função de gerar texto para ativar o modelo
        st.write(texto_resposta)   # exibir resposta na  interface




def resumir(prompt):
    st.markdown("##### cole na caixa de prompt o texto que deseja resumir")
       
    if prompt: # se existir conteudo
        texto_resposta = resumir_texto(prompt) # vai chamar minha função resumir para ativar o modelo
        st.write(texto_resposta)   # exibir resposta na  interface




def abrir_chat(prompt):
    st.markdown("chat selecionado")

    # conteudo do chat de mensagens como lista de dicionarios passada para o modelo realizar a ação
    mensagens = [ {"role": "system", "content": "responda as mensagens do usuario de forma correta, educada e precisa"} ]
     
    if prompt:
        mensagens_usuario = [ {"role": "user", "content": prompt} ]
        mensagens.append(mensagens_usuario)
        mensagens = completar_chat(mensagens) # atualiza a lista de mensagens conforme o modelo responde e o usuario pergunta


# ------------------------------------------------------------------------------------------------------------------



def main_app():  # estrutura principal 

# titulo -> ficará como nome da pagina 
  st.header("HASHIAs", divider=True) 

# subtitulo -> Escolha a IA que mais te ajuda a resolver seu problema 
  st.markdown( "#### Selecione IA que mais te ajuda: ")  #( #### representa tamanho )


# selectbox -> escolher o tipo da IA (gerar texto, abrir chat, resumir texto)
  opcoes = ["gerar texto", "resumir", "abrir chat"]
  ferramenta_selecionada = st.selectbox( " selecione a ferramenta desejada:" , options = opcoes)   # criar uma lista com as opções 


# campo de prompt -> digite o comando 
  prompt = st.chat_input("digite seu prompt")    




  if ferramenta_selecionada == opcoes[0]:
     gerar_texto(prompt)

  elif ferramenta_selecionada == opcoes[1]:
       resumir(prompt)
  else:
       abrir_chat(prompt)



main_app()