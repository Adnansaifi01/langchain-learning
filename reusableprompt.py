from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()

model= ChatGoogleGenerativeAI(
    model="gemini-3.8-flash"
)

prompt=PromptTemplate.from_template(
     "Recommend a {product} within a budget of ₹{budget}. "
     "Suggest 3 options and explain why they are suitable."
)

chain = prompt | model

product = input("Enter product: ")
budget = input("Enter budget: ")

response=chain.invoke({
    "product": product,
    "budget": budget
})

print("AI:", response.content)