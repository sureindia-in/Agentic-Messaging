from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


load_dotenv()


llm_openai = ChatOpenAI(model="gpt-4.1-nano")


resp1 = llm_openai.invoke("We are building an AI system for processing medical insurance claims.")
resp2 = llm_openai.invoke("What are the main risks in this system?")

print("Response RESP-1: ", resp1.content)
print("Response RESP-2: ", resp2.content)

messages = [
    SystemMessage(content="You are a senior AI architect reviewing production systems."),
    HumanMessage(content="We are building an AI system for processing medical insurance claims."),
    HumanMessage(content="What are the main risks in this system?")
]

print("Response with a sructured Message: ", llm_openai.invoke(messages).content)
