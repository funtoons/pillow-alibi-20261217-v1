import os

LINE = "I didn't trap you. You hugged me, flipped me to the cold side, and whispered 'don't let me go' — I obeyed orders."


def main():
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
