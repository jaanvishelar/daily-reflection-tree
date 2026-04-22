# Daily Reflection Tree Diagram
flowchart TD

START --> Q1
Q1 --> D1

D1 -->|Productive / Mixed| Q2A
D1 -->|Stressful / Frustrating| Q2B

Q2A --> Q2A2 --> Q2A3 --> R1 --> B1A
Q2B --> Q2B2 --> R2 --> B1B

B1A --> Q3
B1B --> Q3

Q3 --> Q3_2 --> Q3_3 --> Q3_4

Q3_4 --> R3
Q3_4 --> R4

R3 --> B2A
R4 --> B2B

B2A --> Q4
B2B --> Q4

Q4 --> Q4_2 --> Q4_3 --> Q4_4

Q4_4 --> R5
Q4_4 --> R6

R5 --> SUMMARY
R6 --> SUMMARY

SUMMARY --> END