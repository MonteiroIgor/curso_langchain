# import os
# from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.8-flash", temperature=0.7)

#Funtion
def get_just_text_from_response(response):
    #str: é uma função que converte o objeto de resposta em uma string.
    #strip: Elimina espaços em branco no início e no final da string.
    #isinstance: Verifica se a variável response é do tipo str.
    #startswith: Verifica se a string começa com "[{".
    #ast.literal_eval: Avalia a string como uma expressão Python e a converte em um objeto Python correspondente.
    #len: Retorna o número de itens em um objeto.
    #dict: Verifica se o primeiro item da lista é um dicionário.
    if isinstance(response, str) and response.strip().startswith("[{"):
        try:
            response = ast.literal_eval(response)
        except Exception:
            pass
    if isinstance(response, list) and len(response) > 0:
        first_item = response[0]
        if isinstance(first_item, dict) and 'text'in first_item:
            return first_item['text']
    return str(response)

question = "Quantos anos Jesus tinha quando começou sua missão pública?"
print("Pergunta: " + question)

answer = llm.invoke(question)
final_text = get_just_text_from_response(answer.content)
print(f"Resposta: {final_text}")