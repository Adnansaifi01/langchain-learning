from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

#initialize the model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash"
)

#create dynamic chat prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert {role}. Explain in {style}."),
    ("human", "Explain {topic} .")
])

#connect prompt and model
chain= prompt | llm

#Execute chain
response=chain.invoke({
    "role":"Extraction of digits",
    "style":"simple English",
    "topic":"Extract digits from a string using Python"
})
print(response.content)