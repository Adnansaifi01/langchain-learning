from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash"
)

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot stopped!")
        break

    response = model.invoke(user_input)
    print("AI:", response.content)