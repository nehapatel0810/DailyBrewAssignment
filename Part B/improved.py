
import os
import re
import time
from dotenv import load_dotenv
from groq import Groq

# Connect to Groq
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Load knowledge base
with open("Part B/kb/daily_brew.txt", "r", encoding="utf-8") as file:
    knowledge_base = file.read()

# Split into complete knowledge-base entries
entries = [
    entry.strip()
    for entry in knowledge_base.strip().split("\n\n")
    if entry.strip()
]

# Remove common words
stop_words = {
    "what", "how", "is", "are", "the", "a", "an",
    "in", "to", "for", "of", "can", "i", "do",
    "does", "and", "my", "it", "you", "me",
    "who", "won", "about", "should", "could"
}

# Common word variations
synonyms = {
    "ingredients": "ingredient",
    "beans": "bean",
    "days": "day",
    "lasts": "last",
    "kitne": "how",
    "din": "day",
    "chalega": "last",
    "late": "delivery",
    "angry": "order",
    "pregnant": "pregnancy",
    "shipping": "ship",
    "delivered": "delivery"
}

# Retrieve relevant knowledge-base entries
def retrieve_relevant_entries(question):

    question_words = set(re.findall(r"\w+", question.lower()))

    question_words -= stop_words
    question_words -= {"daily", "brew", "products"}

    for word, replacement in synonyms.items():
        if word in question_words:
            question_words.add(replacement)

    scored_entries = []

    for entry in entries:

        text_part = entry.split("text:", 1)[-1].lower()
        entry_words = set(re.findall(r"\w+", text_part))

        score = len(question_words & entry_words)

        if score > 0:
            scored_entries.append((score, entry))

    scored_entries.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [entry for score, entry in scored_entries[:3]]


# Ask customer question
print("Welcome to Improved Brew Buddy!")
question = input("Ask your question: ")

# Retrieve relevant information
relevant_entries = retrieve_relevant_entries(question)

if relevant_entries:
    context = "\n\n".join(relevant_entries)
else:
    context = "No relevant information was found."

# Send question to AI
start_time = time.time()

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": (
                "You are Brew Buddy, a helpful Daily Brew customer assistant. "
                "Answer using only the provided knowledge. "
                "If information is unavailable, say so. "
                "For medical questions, advise customers to consult their doctor. "
                "Never invent company policies. "
                "Do not claim to check orders or contact support yourself.\n\n"
                "RELEVANT KNOWLEDGE:\n" + context
            )
        },
        {
            "role": "user",
            "content": question
        }
    ],
    temperature=0.2
)

# Calculate response time
latency = time.time() - start_time

# Display answer
print("\nBrew Buddy:", response.choices[0].message.content)

# Display statistics
print("\n--- Usage Statistics ---")
print("Total knowledge-base entries:", len(entries))
print("Retrieved entries:", len(relevant_entries))
print("Input tokens:", response.usage.prompt_tokens)
print("Output tokens:", response.usage.completion_tokens)
print("Latency:", round(latency, 2), "seconds")
