from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

Model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash"
)

prompt =ChatPromptTemplate.from_messages([
    ("system", "Explain {topic} in {language}."),
    ("human", "Give a simple explanation with an example.")
])

chain= prompt| Model

topic = input("Enter topic: ")
language = input("Enter language: ")

response = chain.invoke({
    "topic": topic,
    "language": language
})

print("AI:", response.content)