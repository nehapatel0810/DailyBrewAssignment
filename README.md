
# Daily Brew – Product Showcase & Brew Buddy Chatbot

## Project Overview

Daily Brew is a coffee product showcase and AI-powered customer support chatbot project.

The project is divided into two parts:

- **Part A – Product Showcase:** A responsive website that displays Daily Brew coffee products, product information, customer reviews, FAQs, and promotional offers.
- **Part B – Brew Buddy Chatbot Optimization:** An AI-powered chatbot that answers customer questions using a knowledge base, with a focus on reducing API token usage, estimated costs, and response time.

---

# Part A – Product Showcase

## Features

- Displays Classic Cold Brew and Hazelnut Cold Brew products.
- Dynamically loads product details from JSON files.
- Allows users to switch between products.
- Displays product images, prices, ratings, benefits, and ingredients.
- Includes serving instructions, FAQs, and customer reviews.
- Loads promotional offers from a separate JSON configuration file.
- Automatically displays or hides offers based on their start and end dates.
- Responsive design for desktop and mobile devices.

## Technologies Used

- HTML5
- CSS3
- JavaScript
- JSON

---

# Part B – Brew Buddy Chatbot Optimization

## Features

### 1. Baseline Chatbot

- Sends the complete knowledge base to the LLM.
- Generates answers to customer questions.
- Tracks input tokens, output tokens, and response latency.

### 2. Improved Chatbot

- Uses keyword-based retrieval.
- Selects up to three relevant knowledge-base entries.
- Sends only selected information to the LLM.
- Tracks token usage and response latency.

## Technologies Used

- Python
- Groq API
- GPT-OSS 20B
- Keyword-Based Retrieval
- Pandas
- CSV for Evaluation Results

## Evaluation Setup

- Knowledge-base entries: 20
- Evaluation questions: 15
- Model: `openai/gpt-oss-20b`
- API: Groq

### Baseline vs Improved Results

| Metric | Baseline | Improved |
|---|---:|---:|
| Questions tested | 15 | 15 |
| Total input tokens | 12,051 | 3,891 |
| Total output tokens | 2,030 | 1,981 |
| Average latency | 3.29 sec | 0.79 sec |
| Estimated cost per 1,000 questions | $0.1853 | $0.0916 |

### Key Improvements

- Input token usage reduced by 67.71%.
- Average response latency reduced by approximately 76%.
- Estimated API cost reduced by 50.54%.
- Both chatbot versions successfully completed all 15 evaluation questions.
- Relevant knowledge is retrieved before sending the prompt to the LLM.

## Limitations

- Keyword-based retrieval may miss relevant information when customers use unfamiliar words or phrases.
- Some generated answers may include unsupported details.
- Answer quality requires manual evaluation.

---

# Project Structure

```text
DailyBrewAssignment/
│
├── part A/
│   ├── assets/
│   │   ├── daily-brew-classic.png
│   │   └── daily-brew-hazelnut.png
│   ├── config/
│   │   └── offer.json
│   ├── data/
│   │   ├── classic-cold-brew.json
│   │   └── hazelnut-cold-brew.json
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── Part B/
│   ├── eval/
│   │   ├── baseline_results.csv
│   │   ├── improved_results.csv
│   │   ├── expected.md
│   │   └── questions.txt
│   ├── kb/
│   │   └── daily_brew.txt
│   ├── baseline.py
│   ├── improved.py
│   ├── compare_results.py
│   ├── eval_baseline.py
│   ├── eval_improved.py
│   ├── baseline_output.txt
│   └── PART_B_RESULTS.md
│
├── ai-logs/
│   └── AI_SESSION_LOG.md
│
├── .env.example
├── .gitignore
├── AGENTS.md
├── AI_NOTES.md
├── README.md
└── requirements.txt
```

---

# Setup Instructions

## 1. Clone the Repository

```bash
git clone https://github.com/nehapatel0810/DailyBrewAssignment.git
```

## 2. Open the Project Folder

```bash
cd DailyBrewAssignment
```

## 3. Create a Virtual Environment

```bash
python -m venv venv
```

## 4. Activate the Environment (Windows)

```bash
venv\Scripts\activate
```

## 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 6. Configure the API Key

Create a `.env` file in the project root and add your Groq API key:

```text
GROQ_API_KEY=your_actual_groq_api_key
```

Do not upload your actual `.env` file or API key to GitHub.

---

# How to Run

## Part A – Product Showcase

Start a local server from the project root:

```bash
python -m http.server 8000
```

Open this URL in your browser:

```text
http://localhost:8000/part%20A/
```

## Part B – Brew Buddy Chatbot

Run the baseline chatbot:

```bash
python "Part B/baseline.py"
```

Run the improved chatbot:

```bash
python "Part B/improved.py"
```

Run baseline evaluation:

```bash
python "Part B/eval_baseline.py"
```

Run improved evaluation:

```bash
python "Part B/eval_improved.py"
```

Compare results:

```bash
python "Part B/compare_results.py"
```

---

# Conclusion

The Daily Brew project combines web development and AI-based chatbot optimization.

Part A provides a responsive coffee product showcase with dynamic product information and date-based promotional offers.

Part B demonstrates how keyword-based knowledge retrieval can reduce input token usage, estimated API costs, and response latency in an LLM-powered customer support chatbot.

The evaluation results show a 67.71% reduction in input tokens, approximately 76% lower average latency, and a 50.54% reduction in estimated API cost.
