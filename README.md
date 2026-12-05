# Daily Brew – Brew Buddy Chatbot Optimization

## Project Overview
Brew Buddy is an AI-powered customer support chatbot designed to answer customer questions using the Daily Brew knowledge base.

This project focuses on reducing LLM API costs and response time while maintaining useful and relevant answers.

## Technologies Used
- Python
- Groq API
- GPT-OSS 20B
- Keyword-Based Retrieval
- CSV for Evaluation Results

## Project Features

### 1. Baseline Chatbot
- Sends the complete knowledge base to the LLM.
- Generates answers to customer questions.
- Tracks token usage and response latency.

### 2. Improved Chatbot
- Uses keyword-based retrieval.
- Selects up to three relevant knowledge-base entries.
- Sends only the selected information to the LLM.
- Tracks token usage and response latency.

## Evaluation
- Knowledge-base entries: 20
- Test questions: 15
- Model: openai/gpt-oss-20b

### Baseline vs Improved Results

| Metric | Baseline | Improved |
|---|---:|---:|
| Input tokens | 12,051 | 3,891 |
| Output tokens | 2,159 | 2,329 |
| Average latency | 2.88 sec | 0.85 sec |
| Estimated cost per 1,000 questions | $0.1884 | $0.1000 |

### Key Improvements
- Input token usage reduced by 67.71%.
- Average response latency reduced by approximately 70.49%.
- Estimated API cost reduced by 46.92%.

## Project Structure

- `baseline.py` – Baseline chatbot
- `improved.py` – Optimized chatbot
- `kb/` – Knowledge base
- `eval/` – Evaluation questions and results
- `ai-logs/` – AI session documentation
- `compare_results.py` – Performance comparison
- `PART_B_RESULTS.md` – Detailed results

## Setup Instructions

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder
```bash
cd DailyBrewAssignment
```

### 3. Create a virtual environment
```bash
python -m venv venv
```

### 4. Activate the environment (Windows)
```bash
venv\Scripts\activate
```

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

### 6. Configure the API key

Create a `.env` file in the project root and add:

```text
GROQ_API_KEY=your_actual_groq_api_key
```

### 7. Run the chatbot

Baseline:
```bash
python baseline.py
```

Improved:
```bash
python improved.py
```

## Limitations
- Keyword-based retrieval may miss relevant entries when customers use unfamiliar wording.
- Generated answers may occasionally contain unsupported details.
- Answer quality requires manual evaluation.

## Conclusion
The project demonstrates how keyword-based knowledge retrieval can reduce input token usage, estimated API costs, and response latency in an LLM-powered customer support chatbot.
