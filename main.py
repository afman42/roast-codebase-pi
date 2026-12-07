import os


text = (
    "Your codebase has a 4,000-line helpers.py because accomplices.py "
    "would imply the functions actually worked together."
)
assert 1 <= len(text) <= 140

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as output:
    output.write(text)
