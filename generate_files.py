import os
import random

FOLDER = "data"
NUM_FILES = 15 

keywords_pool = [
    "python", "data", "threading", "multiprocessing",
    "process", "performance", "analysis", "concurrency",
    "algorithm", "memory"
]

templates = [
    "Python is widely used for {topic} and software development.",
    "Efficient {topic} improves application performance and scalability.",
    "In modern computing, {topic} is an essential concept.",
    "Developers often study {topic} to optimize systems.",
    "Understanding {topic} helps in building better applications.",
]


def generate_text():
    text = []

    for _ in range(random.randint(5, 10)):
        topic = random.choice(keywords_pool)
        sentence = random.choice(templates).format(topic=topic)
        text.append(sentence)

    
    for _ in range(3):
        text.append(" ".join(random.sample(keywords_pool, 3)))

    return "\n".join(text)


def main():
    os.makedirs(FOLDER, exist_ok=True)

    for i in range(1, NUM_FILES + 1):
        file_path = os.path.join(FOLDER, f"file{i}.txt")

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(generate_text())

        print(f"Created {file_path}")

    print("\nDone generating files!")


if __name__ == "__main__":
    main()