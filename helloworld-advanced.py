from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

chat = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7)

model = PromptTemplate(
    input_variables=["name"],
    template="Hello, {name}! How are you today?"
)

chain = model | chat

name = input("Enter your name: ")   

result = chain.invoke({"name": name})
print(result)