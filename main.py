import os

TEXT = "By 2030, offices will require a doctor's note for meetings that could've been an email, AI will forge them in Comic Sans, and the robot intern will take minutes and names."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
