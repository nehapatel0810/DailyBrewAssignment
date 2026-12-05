
import os
import time
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Load the complete knowledge base
with open("Part B/kb/daily_brew.txt", "r", encoding="utf-8") as file:
    knowledge_base = file.read()

print("Welcome to Brew Buddy!")
question = input("Ask your question: ")

start_time = time.time()

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": (
                "You are Brew Buddy, a helpful Daily Brew customer assistant. "
                "Answer customer questions using the knowledge base below. "
                "If the answer is not available, say you don't have that information. "
                "Never invent company policies or give medical advice.\n\n"
                "KNOWLEDGE BASE:\n" + knowledge_base
            )
        },
        {
            "role": "user",
            "content": question
        }
    ],
    temperature=0.2
)

end_time = time.time()

print("\nBrew Buddy:", response.choices[0].message.content)
print("\n--- Usage Statistics ---")
print("Input tokens:", response.usage.prompt_tokens)
print("Output tokens:", response.usage.completion_tokens)
print("Latency:", round(end_time - start_time, 2), "seconds")
