# Daily Reflection Tree

A deterministic reflection system that guides users through structured end-of-day self-analysis using a decision tree — without any LLM dependency at runtime.

---

## Overview

This project implements a structured reflection tool based on three psychological axes:

- **Locus of Control** — Internal vs External  
- **Orientation** — Contribution vs Entitlement  
- **Radius of Concern** — Self vs Others  

Instead of generating responses dynamically, the system encodes reflection logic into a predefined decision tree. This ensures consistency, transparency, and predictable outcomes.

---

## Key Features

- Deterministic execution (same input → same output)
- No AI/LLM usage at runtime
- Fixed-option questions (no free-text ambiguity)
- Signal-based tracking across psychological axes
- Structured reflection summaries

---

## System Design

The system is built using a tree-based architecture where each node represents a step in the reflection flow.

### Node Types

- **start** → Initializes the session  
- **question** → Presents fixed choices to the user  
- **decision** → Routes based on selected answers  
- **reflection** → Provides insight based on path taken  
- **bridge** → Transitions between axes  
- **summary** → Final synthesis  
- **end** → Terminates the session  

---

## Architecture

- **Tree Format:** JSON-based structured data  
- **Execution Engine:** Python (CLI-based)  
- **State Management:** Answer tracking + signal accumulation  

---

## Project Structure
reflection-tree.json

agent.py

transcripts/
persona-1.md
persona-2.md

write-up.md

README.md


---

## How to Run

1. Navigate to the agent folder:
2. Run the program: python agent.py
   
---

## Example Behavior

### Persona 1 (External / Entitlement / Self-focused)
- Attributes outcomes to external factors  
- Focuses on recognition  
- Limited perspective  

**Result:** Reflection prompts awareness of personal agency

---

### Persona 2 (Internal / Contribution / Altrocentric)
- Takes ownership of actions  
- Focuses on contribution  
- Considers broader impact  

**Result:** Reinforces constructive behavioral patterns

---

## Design Principles

- **Determinism over generation**  
- **Clarity over complexity**  
- **Structure over ambiguity**  

The system is designed to guide reflection, not prescribe answers.

---

## Future Scope

- Multi-session tracking  
- Visualization dashboard  
- Enhanced branching depth  

---

## Author

Jaanvi Shelar  
https://github.com/jaanvishelar

---

## Note

This project was developed as part of a role-simulation assignment focused on knowledge engineering and structured system design.

