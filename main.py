"""The Funniest Thing Your Phone Would Say - make.fun program/v1 entry."""
import os

LINE = "You drop me, crack my screen, and then blame ME for the glare — I've been carrying this relationship for three years."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
# Entry for make.fun: The Funniest Thing Your Phone Would Say
