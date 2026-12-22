import os

ENTRY = (
    "All night I held the crooked star, lights and an ornament falling "
    "since December 1st; now it's 6 a.m., kids are screaming, my water's "
    "still empty — merry Christmas to everyone who got to sleep."
)


def main():
    # The tree speaks for itself; the program just delivers its one line.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
