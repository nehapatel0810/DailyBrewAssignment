
import os
import time
import csv
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with open("Part B/kb/daily_brew.txt", "r", encoding="utf-8") as file:
    knowledge_base = file.read()

with open("Part B/eval/questions.txt", "r", encoding="utf-8") as file:
    questions = [line.strip() for line in file if line.strip()]

results = []

for number, question in enumerate(questions, start=1):
    print(f"\nTesting question {number}/{len(questions)}")

    start_time = time.time()

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are Brew Buddy, a helpful Daily Brew customer assistant. "
                    "Answer using only the knowledge base. "
                    "If information is missing, say it is unavailable. "
                    "Never invent policies or give medical advice.\n\n"
                    "KNOWLEDGE BASE:\n" + knowledge_base
                )
            },
            {"role": "user", "content": question}
        ],
        temperature=0.2
    )

    latency = time.time() - start_time
    answer = response.choices[0].message.content

    results.append({
        "question": question,
        "answer": answer,
        "input_tokens": response.usage.prompt_tokens,
        "output_tokens": response.usage.completion_tokens,
        "latency_seconds": round(latency, 2)
    })

    print("Answer:", answer)
    print("Input tokens:", response.usage.prompt_tokens)
    print("Output tokens:", response.usage.completion_tokens)
    print("Latency:", round(latency, 2), "seconds")

with open("Part B/eval/baseline_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("\nAll baseline tests completed!")
print("Results saved in Part B/eval/baseline_results.csv")
