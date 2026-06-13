\# 🤖 Rule-Based AI Chatbot — Project 1



\*\*DecodeLabs Industrial Training Kit | Batch 2026\*\*



\## 🎯 What is This?



This is my first AI project — a \*\*rule-based chatbot\*\* that demonstrates how

deterministic AI systems work. Unlike ChatGPT (which guesses answers), this

bot follows explicit rules and never hallucinates.



\*\*Key Learning\*\*: Before building AI that learns, you must master AI that follows rules.



\## 📚 Concepts Demonstrated



| Concept | Simple Explanation | Implementation |

|---------|-----------------|----------------|

| \*\*IPO Model\*\* | Input → Process → Output pipeline | User types → Bot cleans → Bot replies |

| \*\*Sanitization\*\* | Cleaning messy data | `.lower().strip()` makes inputs uniform |

| \*\*Dictionary Lookup\*\* | Instant finding using keys | O(1) hash map vs slow O(n) if-elif |

| \*\*White Box AI\*\* | Fully explainable decisions | Every response traceable to a rule |

| \*\*Fallback Handling\*\* | Graceful failure when unknown | `.get()` with default response |

| \*\*Infinite Loop\*\* | Continuous conversation | `while True` with `break` for exit |



\## 🧠 The Two Types of AI



\### Rule-Based (THIS PROJECT)

\- ✅ Never makes up answers

\- ✅ Fast and predictable

\- ✅ Easy to debug and fix

\- ❌ Can't handle new situations



\### Machine Learning (Future Projects)

\- ✅ Handles new situations

\- ✅ Seems "intelligent"

\- ❌ Can hallucinate (make things up)

\- ❌ Hard to debug (black box)



\*\*Real-world use\*\*: Modern AI uses BOTH. Rule-based systems act as \*\*GUARDRAILS\*\*

(safety filters) for ML systems. Examples: NVIDIA NeMo, Llama Guard.



\## 🚀 How to Run



\### Option 1: Jupyter Notebook (Interactive)

```bash

jupyter notebook chatbot.ipynb

