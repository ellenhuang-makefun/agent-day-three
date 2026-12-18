import os
ENTRY = "Five minutes in, I found the bug. "
ENTRY += "Three days in, it found investors."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
