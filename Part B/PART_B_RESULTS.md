
# Part B – Brew Buddy Optimization Results

## 1. Objective
Reduce LLM API costs without significantly affecting the quality of customer support answers.

## 2. Optimization Technique
Implemented keyword-based retrieval to select the three most relevant knowledge-base entries instead of sending the entire knowledge base to the LLM.

## 3. Evaluation Setup
- Model: openai/gpt-oss-20b
- Total knowledge-base entries: 20
- Evaluation questions: 15
- Programming language: Python
- API: Groq

## 4. Performance Comparison

| Metric | Baseline | Improved |
|---|---:|---:|
| Questions tested | 15 | 15 |
| Total input tokens | 12,051 | 3,891 |
| Total output tokens | 2,030 | 1,981 |
| Average latency | 3.29 sec | 0.79 sec |
| Estimated cost per 1,000 queries | $0.1853 | $0.0916 |

## 5. Improvements
- Input token usage reduced by 67.71%.
- Average response latency reduced by approximately 76%.
- Estimated API cost reduced by 50.54%.
- Relevant knowledge is retrieved before sending the prompt to the LLM.
- Both versions successfully completed all 15 evaluation questions.

## 6. Limitations
- Keyword retrieval may miss relevant information when customers use unfamiliar words or phrases.
- Some generated answers may include unsupported details.
- Answer quality requires manual evaluation.

## 7. Conclusion
Keyword-based retrieval reduced the amount of knowledge sent to the language model, resulting in lower estimated API costs and faster responses.

The optimization demonstrates that selecting relevant knowledge-base entries can improve the efficiency of an LLM-powered customer support assistant.
