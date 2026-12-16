# Optional: send all prompts to a free AI model on your own computer (Ollama).
# 1. Install Ollama from https://ollama.com
# 2. In a terminal run:  ollama pull llama3.2
# 3. Run:  python common/ask_ollama.py A      (or B)
import json
import os
import sys
import urllib.request

MODEL = "llama3.2"
URL = "http://localhost:11434/api/generate"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODULES = {"A": "module_A_root_cause", "B": "module_B_binary"}


def ask(prompt):
    data = json.dumps({"model": MODEL, "prompt": prompt, "stream": False}).encode()
    request = urllib.request.Request(URL, data, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=300) as reply:
        return json.load(reply)["response"]


def main():
    if len(sys.argv) != 2 or sys.argv[1].upper() not in MODULES:
        print("Use: python common/ask_ollama.py A   (or B)")
        return
    folder = os.path.join(ROOT, MODULES[sys.argv[1].upper()])
    for name in sorted(os.listdir(os.path.join(folder, "ai_prompts"))):
        answer_path = os.path.join(folder, "ai_answers", name)
        if not name.endswith(".txt") or os.path.exists(answer_path):
            continue  # already answered
        with open(os.path.join(folder, "ai_prompts", name)) as file:
            prompt = file.read()
        try:
            answer = ask(prompt)
        except OSError as error:
            print("Could not reach Ollama. Is it running?", error)
            return
        with open(answer_path, "w", encoding="utf-8") as file:
            file.write(answer)
        print("Answered", name)


if __name__ == "__main__":
    main()
