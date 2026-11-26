import re

with open(r'C:\Users\user\.gemini\antigravity\brain\497e8b85-d5f7-427f-b10a-8e7958883151\.system_generated\logs\transcript_full.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        pass
    # The last user message contains the prompt
    import json
    data = json.loads(line)
    prompt = data.get('content', '')
    print("Prompt length:", len(prompt))
    with open('scratch/user_srila_prabhupada_input.txt', 'w', encoding='utf-8') as out:
        out.write(prompt)
    print("Saved to scratch/user_srila_prabhupada_input.txt")
