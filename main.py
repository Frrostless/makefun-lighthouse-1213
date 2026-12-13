import os

# Lighthouse keeper last message entry: writes the entry text to entry.txt.
# Version v2.

ENTRY = "To the relief keeper: the third stair complains, the gulls nest where the paint peels, and the light sticks at the second turn if you rush it. Don't rush it. I kept it for the fishing boats first, then for my wife's brother, then just because stopping felt like lying. The sea never once thanked me. I find I don't mind. Lock up when you leave. I never did."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
