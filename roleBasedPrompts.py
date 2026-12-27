
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash"
)

# Create role-based prompt
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an experienced Data Analyst
        with expertise in SQL, Python and Power BI.

        Explain concepts in simple English.
        Give practical examples.
        """
    ),
    (
        "human",
        "Explain {topic} with a practical example."
    )
])

# Dynamic user input
topic = input("Enter a topic: ")

# Generate messages
messages = prompt.invoke({
    "topic": topic
})

# Get response
response = llm.invoke(messages)

print("\nAI Assistant Response:\n")
print(response.content)
