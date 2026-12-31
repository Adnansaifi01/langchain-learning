from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash"
)

class Profile(BaseModel):
    name: str = Field(description="Student's full name")
    age: int = Field(description="Student's age")
    course: str = Field(description="Student's course")
    skills: list[str] = Field(description="Student's skills")
    is_employed: bool = Field(description="Whether the student is employed")

structured_model = model.with_structured_output(Profile)

response = structured_model.invoke(
    "generate a sample student profile."
)
print(response)
