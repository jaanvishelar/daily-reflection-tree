import json

# -----------------------------
# Load Tree
# -----------------------------
with open("reflection-tree.json", encoding="utf-8") as f:
    nodes = json.load(f)

tree = {node["id"]: node for node in nodes}

answers = {}
current = "START"


# -----------------------------
# Helper: safe input
# -----------------------------
def get_valid_choice(options):
    while True:
        try:
            choice = int(input("Choose option: ")) - 1
            if 0 <= choice < len(options):
                return options[choice]
            else:
                print("❌ Invalid choice. Try again.")
        except ValueError:
            print("❌ Please enter a number.")


# -----------------------------
# Helper: find child node
# -----------------------------
def get_child(node_id):
    return next((n for n in nodes if n.get("parentId") == node_id), None)


# -----------------------------
# Run Tree
# -----------------------------
while True:
    node = tree[current]

    # Print text safely
    if node.get("text"):
        print("\n" + node["text"])

    # -------------------------
    # END NODE
    # -------------------------
    if node["type"] == "end":
        break

    # -------------------------
    # QUESTION NODE
    # -------------------------
    if node["type"] == "question":

        options = node["options"]

        for i, opt in enumerate(options, 1):
            print(f"{i}. {opt}")

        answer = get_valid_choice(options)
        answers[current] = answer

        # go to next node
        child = get_child(current)
        if child:
            current = child["id"]
        else:
            print("❌ Tree broken: missing child node")
            break

    # -------------------------
    # DECISION NODE
    # -------------------------
    elif node["type"] == "decision":

        prev_id = node["parentId"]
        user_answer = answers.get(prev_id)

        next_node_id = None

        for rule in node["rules"]:
            if user_answer in rule["if"]:
                next_node_id = rule["goTo"]
                break

        if next_node_id:
            current = next_node_id
        else:
            print("❌ No matching rule found in decision node")
            break

    # -------------------------
    # REFLECTION / BRIDGE / SUMMARY
    # -------------------------
    else:

        # store signals if any
        if "signal" in node:
            answers.setdefault("signals", []).append(node["signal"])

        # priority: explicit target
        if node.get("target"):
            current = node["target"]

        else:
            child = get_child(current)
            if child:
                current = child["id"]
            else:
                break


# -----------------------------
# FINAL SUMMARY OUTPUT
# -----------------------------
print("\n" + "=" * 40)
print("SUMMARY")

print(f"Day Reflection: {answers.get('Q1', 'N/A')}")

print("Signals captured:")
for s in answers.get("signals", []):
    print("-", s)

print("=" * 40)
print("See you tomorrow.")