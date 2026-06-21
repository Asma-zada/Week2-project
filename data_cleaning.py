import json
import random

# file name:
input_file = 'cleaned_examples_v.jsonl'

with open(input_file, 'r', encoding='utf-8') as f:
    content = f.read().strip()

# if all are in one line, break it after this '}'
content = content.replace('}{', '}\n{')
lines = content.split('\n')

data = []
for line in lines:
    line = line.strip()
    if line:
        try:
            obj = json.loads(line)
            data.append(obj)
        except:
            continue

print(f"Total read: {len(data)} examples")

# Clean + Deduplicate
cleaned = []
seen = set()

for item in data:
    inst = item.get('instruction', '').strip()
    resp = item.get('response', '').strip()
    
    if not inst or not resp or inst in seen:
        continue
    
    resp = resp.replace('server,and', 'server, and').replace(' ,', ', ')
    seen.add(inst)
    cleaned.append({"instruction": inst, "response": resp})

# new files create
with open('cleaned_examples_v2.jsonl', 'w', encoding='utf-8') as f:
    for item in cleaned:
        f.write(json.dumps(item, ensure_ascii=False) + '\n')

random.shuffle(cleaned)
split = int(len(cleaned) * 0.8)
train = cleaned[:split]
test = cleaned[split:]

with open('train_v2.jsonl', 'w') as f:
    for item in train: f.write(json.dumps(item, ensure_ascii=False) + '\n')

with open('test_v2.jsonl', 'w') as f:
    for item in test: f.write(json.dumps(item, ensure_ascii=False) + '\n')

print(f"\n Done! Cleaned: {len(cleaned)}")
print(f"Train: {len(train)} | Test: {len(test)}")