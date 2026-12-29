"""Run python baggage.py to inspect the prompt. Add --live for a configured model."""
from pathlib import Path
import os, json, re, sys
from urllib.request import Request, urlopen

def words(text):
    return set(re.findall(r"[a-z]+", text.lower()))

def retrieve(question, rules):
    # These three fields are required for this tiny fare table.
    keys = words(question) & {"basic", "flex", "cabin", "checked", "bags"}
    matches = [r for r in rules if keys <= words(r)]
    return matches[0] if len(matches) == 1 and len(keys) == 3 else None

def generate(prompt):
    # Use a chat-completions-compatible endpoint of your choice.
    data = {"model": os.environ["CHAT_MODEL"],
            "messages": [{"role": "user", "content": prompt}]}
    req = Request(os.environ["CHAT_URL"], json.dumps(data).encode(),
                  {"Content-Type": "application/json",
                   "Authorization": "Bearer " + os.environ["CHAT_KEY"]})
    with urlopen(req, timeout=30) as response:
        return json.load(response)["choices"][0]["message"]["content"]

def main():
    rules = Path(__file__).with_name("fares.txt").read_text(encoding="utf8").splitlines()
    question = "Basic cabin bags, 6 kg + 2 kg. Am I over?"
    rule = retrieve(question, rules)
    if not rule:
        print("Please confirm your fare and bag type.")
        return
    prompt = f"""Use only this rule. Cite its ID.
Rule: {rule}
Question: {question}"""
    print(prompt)
    if "--live" in sys.argv:
        answer = generate(prompt)
        print(answer)

if __name__ == "__main__":
    main()
