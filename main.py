import os
import threading_version
import multiprocessing_version

DATA_FOLDER = "data"


def get_files():
    return [
        os.path.join(DATA_FOLDER, f)
        for f in os.listdir(DATA_FOLDER)
        if f.endswith(".txt")
    ]


def get_keywords():
    user_input = input("Enter keywords separated by commas (or 'exit' to quit): ")

    # Exit condition
    if user_input.lower() == "exit":
        return None

    # Convert input to list
    keywords = [word.strip() for word in user_input.split(",") if word.strip()]

    # NOT exit on empty Enter
    if not keywords:
        print("⚠️ No keywords entered. Please try again.")
        return []

    return keywords


def main():
    files = get_files()

    if not files:
        print("\n⚠️ ERROR: No .txt files found in 'data/' folder!")
        print("👉 Run first:\n   python generate_files.py\n")
        return

    while True:
        print("\n======================================")
        print("TEXT SEARCH SYSTEM")
        print("======================================\n")

        keywords = get_keywords()

        # Exit only when user types "exit"
        if keywords is None:
            print("Exiting program...")
            break

        # If empty input → restart loop
        if not keywords:
            continue

        print("\n================ THREADING ================\n")
        threading_version.run(files, keywords)

        print("\n================ MULTIPROCESSING ================\n")
        multiprocessing_version.run(files, keywords)


if __name__ == "__main__":
    main()