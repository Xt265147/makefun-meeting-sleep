"""Meeting doze excuse: beta-testing the replay function."""
from pathlib import Path

line = "Sorry, I wasn't asleep, I was beta-testing the meeting's replay function, and honestly the dream had clearer action items."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
