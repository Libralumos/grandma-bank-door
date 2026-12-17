import os

ENTRY = "Grandma, I guard the bank's front door from burglars who never leave their couches, then write reports proving the door stayed shut."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
