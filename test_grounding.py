
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key
project_folder = Path(__file__).resolve().parent
load_dotenv(project_folder / ".env", override=True)

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found")

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    max_retries=0
)

# Test Google Search grounding
try:
    response = llm.invoke(
        "Find one official government source about Pongal in Tamil Nadu. "
        "Give a short answer.",
        tools=[{"google_search": {}}]
    )

    print("GROUNDING TEST SUCCESS!")
    print(response.content)

except Exception as e:
    print("GROUNDING TEST FAILED")
    print(type(e).__name__)
    print(str(e))
