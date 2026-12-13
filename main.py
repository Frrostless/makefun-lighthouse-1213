import os

# Lighthouse keeper last message entry: writes the entry text to entry.txt.
# Version v4.

ENTRY = "Final night. I have written my name in the log every day for 38 years and it looks like a stranger's now. The light turned, the sea answered, nobody drowned on my watch that I know of—\"that I know of\" is the honest part, and I've carried it. Leave my coat on the hook. The next keeper will be cold the first night and pretend not to be. I know. I left it on purpose."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
