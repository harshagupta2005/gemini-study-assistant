import os
from google import genai
from google.genai import types

def get_topic_checklist(topic: str) -> str:
    """Returns key concepts to revise for a given technical topic."""
    checklists = {
        "spring security": "JWT Authentication, SecurityFilterChain, PasswordEncoder, Role-Based Access",
        "llms": "System Prompting, Context Engineering, Function Calling, RAG, Evaluation",
    }
    return checklists.get(topic.lower(), f"Core fundamentals, hands-on implementation, and edge cases for {topic}.")

client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Give me a quick revision plan for LLMs.",
    config=types.GenerateContentConfig(
        system_instruction="You are a concise technical interview mentor. Always use the checklist tool before answering.",
        tools=[get_topic_checklist],
        temperature=0.3,
    ),
)

print(response.text)
