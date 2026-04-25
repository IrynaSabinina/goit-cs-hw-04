import multiprocessing
import time
from collections import defaultdict


def worker(files, keywords, queue):
    result = defaultdict(set)

    try:
        for file in files:
            try:
                with open(file, "r", encoding="utf-8") as f:
                    text = f.read().lower()

                    for word in keywords:
                        if word.lower() in text:
                            result[word].add(file)

            except FileNotFoundError:
                print(f"[PROCESS] File not found: {file}")

        queue.put(result)

    except Exception as e:
        print(f"[PROCESS ERROR] {e}")


def run(files, keywords, num_processes=4):
    start_time = time.time()

    queue = multiprocessing.Queue()
    processes = []

    chunk_size = max(1, len(files) // num_processes)
    chunks = [files[i:i + chunk_size] for i in range(0, len(files), chunk_size)]

    # Start processes
    for chunk in chunks:
        p = multiprocessing.Process(target=worker, args=(chunk, keywords, queue))
        processes.append(p)
        p.start()

    # Wait for all processes to finish
    for p in processes:
        p.join()

    # COLLECT RESULTS 
    final_result = defaultdict(set)

    for _ in range(len(processes)):
        partial = queue.get()
        for k, v in partial.items():
            final_result[k].update(v)

    # Convert sets → lists
    final_result = {k: list(v) for k, v in final_result.items()}

    print("RESULT:", final_result)
    print("TIME:", round(time.time() - start_time, 4), "seconds")

    return final_result