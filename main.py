import os

TEXT = (
    "I'm out until Monday, teaching my inbox object permanence: "
    "until then, as far as it's concerned, you do not exist."
)


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
