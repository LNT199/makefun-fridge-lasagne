import os
from pathlib import Path

ENTRY = "3am. Your brother ate your labelled lasagne at 2:41 and blamed the cat. The cat's been asleep on me since midnight. I keep timestamps."

def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
