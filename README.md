# Daily Reflection Tree

A deterministic psychological reflection system that guides users through structured self-analysis at the end of the day.

---

## 🧠 What it does
- Asks structured questions
- Branches based on user responses
- Tracks psychological signals
- Produces a final reflection summary

---

## ⚙️ Architecture
- JSON-based decision tree
- Python execution engine (no LLM)
- Signal-based tracking system

---

## 📂 Structure
tree/ → reflection tree
agent/ → execution engine
transcripts/ → example runs

---

## 🚀 How to run

```bash
python agent.py