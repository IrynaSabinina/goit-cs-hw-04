import threading
import time
from collections import defaultdict


def worker(files, keywords, result):
    try:
        for file in files:
            try:
                with open(file, "r", encoding="utf-8") as f:
                    text = f.read().lower()

                    for word in keywords:
                        if word.lower() in text:
                            result[word].add(file)

            except FileNotFoundError:
                print(f"[THREAD] File not found: {file}")

    except Exception as e:
        print(f"[THREAD ERROR] {e}")


def run(files, keywords, num_threads=4):
    start_time = time.time()

    result = defaultdict(set)
    threads = []

    chunk_size = max(1, len(files) // num_threads)
    chunks = [files[i:i + chunk_size] for i in range(0, len(files), chunk_size)]

    for chunk in chunks:
        t = threading.Thread(target=worker, args=(chunk, keywords, result))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    final_result = {k: list(v) for k, v in result.items()}

    print("RESULT:", final_result)
    print("TIME:", round(time.time() - start_time, 4), "seconds")

    return final_result