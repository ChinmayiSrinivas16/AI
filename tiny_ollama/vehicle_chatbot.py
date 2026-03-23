import requests
import json
import textwrap

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "Mistral"  # you can change to mistral

SYSTEM_PROMPT = """
You are an automotive vehicle support assistant.

Return ONLY valid JSON in this format:

{
  "issue_category": "...",
  "severity": "...",
  "possible_causes": ["...", "..."],
  "immediate_actions": ["...", "..."],
  "visit_service_center_when": ["...", "..."],
  "customer_message": "..."
}
"""


# -----------------------------
# API CALL
# -----------------------------
def ask_ollama(prompt: str) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    return response.json()["response"]


# -----------------------------
# BUILD PROMPT
# -----------------------------
def build_prompt(user_issue: str) -> str:
    return f"{SYSTEM_PROMPT}\nUser Issue: {user_issue}"


# -----------------------------
# JSON PARSER
# -----------------------------
def parse_json(output: str):
    try:
        return json.loads(output)
    except:
        start = output.find("{")
        end = output.rfind("}")
        if start != -1 and end != -1:
            try:
                return json.loads(output[start:end+1])
            except:
                return None
    return None


# -----------------------------
# DISPLAY OUTPUT
# -----------------------------
def print_result(data: dict):
    print("\n" + "=" * 60)
    print(" VEHICLE SUPPORT RESPONSE ")
    print("=" * 60)

    print(f"Category : {data.get('issue_category')}")
    print(f"Severity : {data.get('severity')}")

    print("\nPossible Causes:")
    for i in data.get("possible_causes", []):
        print(f"- {i}")

    print("\nImmediate Actions:")
    for i in data.get("immediate_actions", []):
        print(f"- {i}")

    print("\nService Center When:")
    for i in data.get("visit_service_center_when", []):
        print(f"- {i}")

    print("\nMessage:")
    print(textwrap.fill(data.get("customer_message", ""), width=60))

    print("=" * 60 + "\n")


# -----------------------------
# MAIN CHAT LOOP
# -----------------------------
def main():
    print("\n🚗 AI Vehicle Support Chatbot (Ollama)")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("Enter vehicle issue: ").strip()

        # Exit
        if user_input.lower() == "exit":
            print("Goodbye 👋")
            break

        # ❌ Ignore numbers
        if user_input.isdigit():
            print("❌ Numbers are not allowed. Please describe the issue.\n")
            continue

        # ❌ Ignore non-text (like 123@@@)
        if not any(c.isalpha() for c in user_input):
            print("❌ Please enter meaningful text.\n")
            continue

        # Build prompt
        prompt = build_prompt(user_input)

        try:
            response = ask_ollama(prompt)
            parsed = parse_json(response)

            if parsed:
                print_result(parsed)
            else:
                print("⚠ Model returned invalid format:\n")
                print(response)

        except requests.exceptions.ConnectionError:
            print("❌ Ollama not running. Start it first.\n")

        except Exception as e:
            print(f"❌ Error: {e}")


if __name__ == "__main__":
    main()