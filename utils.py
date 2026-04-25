from collections import defaultdict


def merge_results(partials):
    """
    Merge multiple partial results into one dictionary.
    Each partial is: {keyword: set(files)}
    """
    final = defaultdict(set)

    for partial in partials:
        for keyword, files in partial.items():
            final[keyword].update(files)

    return {k: list(v) for k, v in final.items()}


def print_result(title, result):
    print(f"\n{title}")
    print("-" * len(title))
    print(result)