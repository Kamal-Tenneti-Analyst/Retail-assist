# RetailAssist: AI Chatbot for Customer Queries

> Quick answers first, a real agent when it matters.
![image alt](https://github.com/Kamal-Tenneti-Analyst/Retail-assist/blob/7e58e3c980ab6ac2ea684918ab2cbc1f7eda58e4/Screenshot%202026-12-26%20095650.png)
## Summary
RetailAssist is a basic NLP chatbot for a made-up online store. It answers common questions about orders, delivery, cancellations, returns, refunds, addresses and payments. Urgent or unclear messages are handed to a support agent.

## Problem
Support agents spend time answering the same simple questions again and again.

## How it works
1. The customer types a question.
2. Urgent words (such as "damaged" or "complaint") send it straight to an agent.
3. Otherwise, TF-IDF similarity finds the closest saved question.
4. If the match is weak, the bot hands over to an agent.
5. Handed-over messages are saved in `handover_log.txt`.

The handover is simulated: the bot shows a message but does not connect to a live agent.

## Tools used
- **Version 1:** Python, scikit-learn
- **Version 2:** IBM watsonx Orchestrate (trial)

## Version 2: watsonx Orchestrate agent
I rebuilt the FAQ assistant as an agent in watsonx Orchestrate, using `RetailAssist_FAQ.docx` as its knowledge and written behaviour instructions. It is a draft agent and is not deployed.

| Test | Result |
| --- | --- |
| When will I get my refund? | Answered from the FAQ file |
| I received a damaged item | Handover message |
| I don't want to cancel my order | Handover message |
| Do you sell laptops? | Handover message |

The handover is a message only.

## How to run
```bash
pip install scikit-learn
python retail_assist.py
```
Type `exit` to stop.

## Limitations
- Knows only a small set of questions.
- Can misread wording it has not seen.
- Handles negation only for "not" and "don't", by handing over to an agent.
- Does not remember earlier messages.
- Store policies are made up. No real customer or company data is used.
- Version 1 does not use generative AI or IBM watsonx.

## What I built
- A Python chatbot that answers store questions with TF-IDF similarity
- Handover messages and logging for urgent or unclear queries
- Small talk replies, a warranty answer and a simple negation rule
- A draft agent in watsonx Orchestrate with an FAQ document and behaviour instructions

## What I learned
- How text matching picks the closest question, and why a confidence limit matters
- That testing finds real problems: "I don't want to cancel" first got the cancellation answer
- The difference between a keyword-based bot and an agent that uses a language model
- How to give an agent knowledge and instructions in watsonx Orchestrate

## Future improvements
- Order status lookup using an API
- Sending complaints to the right team
- A real handover to a support agent
