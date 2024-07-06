from typing import List
from collections import Counter
import math

def mean(results: List[int]) -> float:
    if not results:
        raise ValueError("Results list cannot be empty.")
    return sum(results) / len(results)

def median(results: List[int]) -> float:
    if not results:
        raise ValueError("Results list cannot be empty.")
    sorted_results = sorted(results)
    n = len(sorted_results)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_results[mid - 1] + sorted_results[mid]) / 2.0
    else:
        return float(sorted_results[mid])

def mode(results: List[int]) -> int:
    if not results:
        raise ValueError("Results list cannot be empty.")
    counter = Counter(results)
    return counter.most_common(1)[0][0]

def stddev(results: List[int]) -> float:
    if not results:
        raise ValueError("Results list cannot be empty.")
    m = mean(results)
    variance = sum((x - m) ** 2 for x in results) / len(results)
    return math.sqrt(variance)
