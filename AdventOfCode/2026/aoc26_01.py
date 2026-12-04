# Advent of Code
year = 2026
day = 1

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic

text0 = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
text1 = aocd.get_data(day=day, year=year)

if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().splitlines()
    arr = np.array(text, dtype=int)
    vals, counts = np.unique(arr, return_counts=True)
    ordered = np.argsort(counts)

    top_3 = vals[ordered[-3:]]
    pone = np.prod(top_3)

    print(f"AOC {year} day {day}  Part One: {pone}")

    bottom_3 = vals[ordered[:3]]
    ptwo = np.prod(bottom_3)
    print(f"AOC {year} day {day}  Part Two: {ptwo}")
