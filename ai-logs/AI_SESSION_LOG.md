# AI Session Log – Daily Brew Assignment

## About This Log

I used ChatGPT while working on this assignment whenever I got stuck or needed help understanding something. I mainly used it for coding guidance, fixing errors, improving the design, and understanding how different parts of the project work.

I did not just copy everything directly. I tried the code, checked the output, and asked for changes whenever something was not working as expected.

## Part A – Product Showcase Website

- I started by asking ChatGPT how to create the product page using HTML, CSS, and JavaScript.
- I created separate JSON files for the Classic Cold Brew and Hazelnut Cold Brew products.
- I took help to load product details dynamically instead of writing all the information directly in HTML.
- I added product images, prices, ingredients, benefits, FAQs, reviews, and serving instructions.
- I also created a separate JSON configuration file for the promotional offer.
- I used ChatGPT when I faced issues with image sizes, extra spacing, and image cropping on mobile screens.
- I tested both products to check whether their information was loading correctly.
- I also changed the offer dates to check whether the banner disappeared when the offer was inactive.

## Part B – Brew Buddy Chatbot

- I started by setting up Python and creating a virtual environment.
- I took help from ChatGPT to understand the starter code and connect the Groq API.
- First, I worked on the baseline chatbot, which sends the complete knowledge base with every question.
- After that, I worked on the improved chatbot using keyword-based retrieval.
- I used ChatGPT to understand how to select only the relevant knowledge-base entries instead of sending everything.
- I faced some issues while testing the chatbot and shared the terminal output with ChatGPT to understand and fix them.
- I created a set of 15 questions to test both chatbot versions.
- I also created evaluation scripts to compare their token usage, response time, and estimated cost.

## Results I Got

After running the comparison script, I got these results:

| Metric | Baseline | Improved |
|---|---:|---:|
| Input tokens | 12,051 | 3,891 |
| Output tokens | 2,030 | 1,981 |
| Average latency | 3.29 sec | 0.79 sec |
| Estimated cost per 1,000 questions | $0.1853 | $0.0916 |

The improved chatbot reduced input tokens by 67.71%, average response time by approximately 76%, and estimated cost by 50.54%.

## Other Help I Took

- I used ChatGPT to understand Git commands and fix issues while pushing my project to GitHub.
- I also took help writing and updating the README file.
- I asked for explanations whenever I did not understand a particular part of the code.

## My Experience

This assignment helped me understand how AI can be used during actual development. I learned that getting code from an AI tool is not enough. We also need to run it, check whether it works, understand the output, and make changes when needed.

I used ChatGPT as a helper throughout the project, but I tested the website, chatbot, and evaluation scripts myself.

**GitHub Repository:**  
https://github.com/nehapatel0810/DailyBrewAssignment