import os

# Lighthouse keeper last message entry: writes the entry text to entry.txt.
# Version v3.

ENTRY = "To my daughter, if the company forwards this: I kept the light because your mother once said a steady thing was worth more than a bright one. She meant me, I think. I tried to be both and managed one. The house is yours, the logbooks too; the sea can keep the rest. Don't climb up here to grieve. Watch from the shore. It looks kinder from the shore. Everything does."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
