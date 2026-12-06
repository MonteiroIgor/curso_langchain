# import os
# from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# load_dotenv()

llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)

question = "Quantos anos Jesus tinha quando começou sua missão pública?"
print("Pergunta: " + question)

answer = llm.invoke(question)
print("Resposta: " + answer.content)