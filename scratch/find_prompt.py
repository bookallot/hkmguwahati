import json

found = False
with open(r'C:\Users\user\.gemini\antigravity\brain\497e8b85-d5f7-427f-b10a-8e7958883151\.system_generated\logs\transcript_full.jsonl', 'r', encoding='utf-8') as f:
    for idx, line in enumerate(f):
        if 'Check Srila-Prabhupada page HTML and CSS' in line:
            data = json.loads(line)
            content = data.get('content', '')
            print(f"Found at line {idx}, content length: {len(content)}")
            with open('scratch/user_srila_prabhupada_input.txt', 'w', encoding='utf-8') as out:
                out.write(content)
            found = True
            break

if not found:
    print("Not found in transcript_full, searching transcript.jsonl...")
    with open(r'C:\Users\user\.gemini\antigravity\brain\497e8b85-d5f7-427f-b10a-8e7958883151\.system_generated\logs\transcript.jsonl', 'r', encoding='utf-8') as f:
        for idx, line in enumerate(f):
            if 'Check Srila-Prabhupada page HTML and CSS' in line:
                data = json.loads(line)
                content = data.get('content', '')
                print(f"Found in transcript at line {idx}, length: {len(content)}")
                with open('scratch/user_srila_prabhupada_input.txt', 'w', encoding='utf-8') as out:
                    out.write(content)
                break
