#titulo
#input do chat
#a cada mensagem enviada
    # Mostrar a mensagem que o usuario fez ao chat
    #enviar a mensagem para IA responder
    # aparecer na tela a respostar da IA

# Import
import streamlit as st 
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

openai_key = os.getenv("OPENAI_KEY")
modelo = OpenAI(api_key=openai_key)

# Titulo
st.write("### Mesquita ChatBot IA")

# Envio/armazenamento/Resposta/exibiçao
if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

#historixo de mensagem
for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

# mensagem usuario
mensagem_usario = st.chat_input("Lança para o MesquitinhaIA")

if mensagem_usario:     
    st.chat_message("user").write(mensagem_usario)
    mensagem = {"role": "user", "content": mensagem_usario}
    st.session_state["lista_mensagens"].append(mensagem)
   
   # resposta da IA
    resposta_modelo = modelo.chat.completions.create(
        messages=st.session_state["lista_mensagens"],
        model="gpt-4o"
    )
    print(resposta_modelo)
    resposta_ia = resposta_modelo.choices[0].message.content
    
    # exibir a resposta
    st.chat_message("assistant").write(resposta_ia)
    mensagem_ia = {"role": "assistant", "content": resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)
    
