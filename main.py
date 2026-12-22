import os

LINE = ("I didn't jam — your 80 gsm paper staged a coup, fed itself through at a "
        "45-degree angle, and now I'm the villain in your printing story.")

assert 1 <= len(LINE) <= 200, len(LINE)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)
os.chmod(path, 0o644)
print("wrote %d bytes to %s" % (len(LINE), path))
