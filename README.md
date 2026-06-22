# Milestone 01: Rule-Based AI Chatbot (The Logic Engine)

## 📌 Project Overview
This project serves as the foundational milestone for the DecodeLabs AI Engineering Track. The goal is to construct a high-precision, deterministic control layer (a "White Box" system) that guarantees 100% hard-coded safety, zero risk of hallucination, and instant response execution. 

Before managing the probabilistic nature of Large Language Models (LLMs), this architecture establishes the fundamental guardrails required for human-machine interaction through pure programmatic decision-making.

---

## 🏗️ Architecture Blueprint (IPO Model)
The system strictly adheres to the **Input-Process-Output (IPO) model** layout:

1. **Input & Sanitization:** Raw user strings are captured, stripped of trailing whitespaces, and normalized to lowercase to prevent structural mismatches.
2. **Process (The Logic Skeleton):** An active, continuous execution loop maps sanitized inputs against an explicit intent database.
3. **Output (Feedback Loop):** Delivers instantaneous feedback or engages a fallback handler if the user input doesn't match an established rule.

---

## ⚡ Algorithmic Efficiency: Moving Away from the Anti-Pattern
A naive approach to building rule-based systems relies on a cascading `if-elif` ladder. However, as outlined in **Artificial intelligence P1.pdf**, this introduction of linear complexity ($O(n)$) acts as a structural weakness creating high technical debt and cascading points of failure at scale.
