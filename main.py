from pathlib import Path

PARTS = [
    "Grandma, I guard the bank's front door from burglars who never leave their couches,",
    "then write reports proving the door stayed shut.",
]
ENTRY = " ".join(PARTS)


def write_entry():
    destination = Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
