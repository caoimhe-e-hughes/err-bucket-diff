import collections, difflib, sys

sys.stdout.reconfigure(line_buffering=True)
path = sys.argv[1]
counts = collections.Counter()
with open(path, "r", encoding="utf-8") as fh:
    for line in fh:
        code = line.split()[0] if line.strip() else "empty"
        counts[code] += 1
after = [f"{k}: {v}" for k, v in sorted(counts.items())]
for diff_line in difflib.unified_diff([], after, fromfile="base", tofile=path):
    print(diff_line)