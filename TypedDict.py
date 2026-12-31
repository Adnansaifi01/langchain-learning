from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from typing_extensions import TypedDict


    
load_dotenv()

model = ChatGoogleGenerativeAI(
    
    model="gemini-3.8-flash"
    )

class Student(TypedDict):
    name: str
    age: int
    skills: list[str]
    

structured_model = model.with_structured_output(Student)

response = structured_model.invoke(
    "Generate a student profile."
)

print(response)
print(response["name"])