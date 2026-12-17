import os

ENTRY = "I'm a prompt engineer, Gran: I ask the computer nicely, then ask again slower, like you with Grandad."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
