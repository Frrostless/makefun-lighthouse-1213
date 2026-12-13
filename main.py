import os

# Lighthouse keeper last message entry: writes the entry text to entry.txt.
# Version v1.

ENTRY = "They are automating the light tomorrow. Fine. Machines don't get lonely, and lonely was most of the job. But a machine won't notice when a boat is late, or keep the kettle on past reason, or talk to the fog so the fog talks back less. I kept this light for the ones who were late. Whoever reads this: if you're late, it was lit for you. It still is, tonight."

assert 1 <= len(ENTRY) <= 500, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
