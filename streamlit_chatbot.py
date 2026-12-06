from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.prompts import PromptTemplate
import streamlit as st

# Config app page
st.set_page_config(page_title="Chatbot Inicial", page_icon="🤖")
st.title("🤖 Chatbot Inicial com LangChain")
st.markdown("Esse é um chatbot inicial usando LangChain e Streamlit. Digite sua pergunta abaixo e o modelo responderá com base no histórico do chat.")

with st.sidebar:
    st.header("Configuração")
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.5, 0.1)
    model_name = st.selectbox("Modelo", ["gpt-3.5-turbo", "gpt-4", "gpt-4o-mini"])


    chat_model = ChatOpenAI(model_name=model_name, temperature=temperature)


# Init chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Create a prompt template for the chatbot
prompt_template = PromptTemplate(
    input_variables=["message", "chat_history"],
    template="""Você é um assistente de IA útil. 
        Use o histórico do chat para fornecer respostas precisas e relevantes.: 
        {chat_history}
        
        Responda de maneira clara a seguinte pergunta: {message}"""
)

# Criar a cadeia de prompt e modelo de chat
chain = prompt_template | chat_model

# Show chat messages from history on app rerun
for msg in st.session_state.messages:
    if isinstance(msg, SystemMessage):
        #Dont show system messages in the chat history
        continue    
    role = "assistant" if isinstance(msg, AIMessage) else "user"

    with st.chat_message(role):
        st.markdown(msg.content)

if st.button("🗑️ Nova Conversa"):
    st.session_state.messages = []
    st.rerun()

# Input area for user to type their message
question = st.chat_input("Type your message here: ")

if question:
    #Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(question)

    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""

            # Stream the response from the model
            for chunk in chain.stream({"message": question, "chat_history": st.session_state.messages}):
                full_response += chunk.content
                response_placeholder.markdown(full_response + "▌")

            response_placeholder.markdown(full_response)  # Final response without the cursor

        st.session_state.messages.append(HumanMessage(content=question))
        st.session_state.messages.append(AIMessage(content=full_response))
        
    except Exception as e:
        st.error(f"Erro ao gerar resposta: {str(e)}")
        st.info("Verificar se API Key está configurada corretamente.")
    