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
i
print("Response with a sructured Message: ", llm_openai.invoke(messages).content)


"""
Reflection:

1. Why did string-based invocation fail?
    String-based invocation give proper context to the LLM. 
    No history of previous conversations without specifying in the current request.
     
2. Why does message-based invocation work?
    Message-based invocation provides a structured context to the LLM by telling the Roles and responsibilities as a pre-context.
    The entire message acts as a context and so all HumanMessages are considers history, like above with 2 HumanMessages.
    
3. What would break in a production AI system if we ignore message history?
    LLM assumes each conversation as an independent conversation
    Cannot provide correct answers when questioned based on previous conversation.
        
"""