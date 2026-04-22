# Daily Reflection Tree – Design Document

## 1. Objective
The goal of this system is to create a deterministic reflection tool that helps an employee understand *how they showed up during the day*, not just what happened.

The reflection is structured across three psychological axes:
- **Locus of Control** (Did I see agency or external factors?)
- **Contribution vs Entitlement** (Did I focus on giving or expecting?)
- **Radius of Concern** (Was my thinking self-focused or outward-looking?)

The system is designed to guide awareness through structured choices rather than open-ended introspection.

---

## 2. Design Philosophy
The system intentionally avoids LLM usage at runtime to ensure:
- **Determinism** — same inputs always produce the same outputs  
- **Auditability** — every reflection can be traced to a path  
- **Consistency** — no variation in tone or advice across sessions  

Instead of generating responses, the intelligence is encoded directly into the tree structure.

The experience is designed to feel like a guided conversation, not a survey.

---

## 3. Tree Design
The system is implemented as a directed tree where each node has a clear role:

- **Question Nodes** → collect structured input using fixed options  
- **Decision Nodes** → route based on previous answers  
- **Reflection Nodes** → provide contextual insight without judgment  
- **Bridge Nodes** → transition between psychological axes  
- **Summary Node** → consolidate the journey into a closing reflection  

The tree progresses sequentially across the three axes:
1. Understanding control (Axis 1)
2. Shifting to contribution (Axis 2)
3. Expanding perspective (Axis 3)

Each axis builds on the previous one, creating a coherent reflection flow.

---

## 4. Psychological Framework
The design is grounded in established behavioral and organizational psychology:

- **Julian Rotter (Locus of Control)**  
  Used to distinguish between internal agency and external attribution.

- **Carol Dweck (Growth Mindset)**  
  Guides questions toward effort, learning, and adaptability.

- **Organ (Organizational Citizenship Behavior)**  
  Helps identify contribution beyond formal responsibilities.

- **Maslow (Self-Transcendence)**  
  Shapes the final axis by encouraging outward-oriented thinking.

The goal is not to diagnose the user, but to help them *notice patterns*.

---

## 5. Design Trade-offs
Several trade-offs were made to maintain clarity and determinism:

- **Fixed options instead of free text**  
  Ensures structured branching but limits nuance.

- **Shallow but broad branching**  
  Keeps the flow simple, but reduces deep personalization.

- **Non-judgmental reflections**  
  Avoids labeling behavior as “good” or “bad,” focusing instead on awareness.

These decisions prioritize usability and consistency over complexity.

---

## 6. Improvements (Future Scope)
With more time, the system can be extended in the following ways:

- **Multi-day tracking**  
  Identify behavioral patterns across time.

- **Signal-based summaries**  
  Dynamically adjust reflections based on accumulated signals.

- **Adaptive depth**  
  Expand or shorten the tree based on user engagement.

- **Visualization layer**  
  Show users their reflection patterns across axes.

---

## 7. Key Insight
The most important design principle is:

> Reflection should not tell the user what they are —  
> it should help them see it themselves.

This system achieves that through structured, deterministic guidance.