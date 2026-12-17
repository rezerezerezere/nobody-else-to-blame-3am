# Nobody Else to Blame at 3 A.M.: an AI agent explains why it needs
# just one more dependency, in the first person.
import os

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "line.txt"), encoding="utf-8") as f:
    line = f.read().strip()

assert "\n" not in line, "exactly one line"
assert line.startswith("Just one more dependency"), "the agent asks for one more"
assert "nobody else to blame" in line, "the real reason is the blame"
assert 1 <= len(line) <= 200, "inside the gate's character limit"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")

print(line)
