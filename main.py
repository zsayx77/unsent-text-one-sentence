import os

TEXT = (
    "Hey, I found your hoodie wedged behind my dryer in March and wore it "
    "to buy groceries like that was normal, which is exactly why I never "
    "texted you about it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
