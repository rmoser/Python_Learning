# Advent of Code
year = 2026
day = 3

import aocd
import numpy as np
import scipy.signal as sig
import os
import utils
from pprint import pprint
from icecream import ic

text0 = """#####
#####
#####
#####
#####
"""
text1 = aocd.get_data(day=day, year=year)

def square_array(size: int) -> np.ndarray:
    arr = np.zeros((size, size), dtype=int)
    arr[(0, 0, -1, -1), (0, -1, 0, -1)] = 1
    return arr

def count_squares(size:int, arr: np.array, rot: bool=False) -> int:
    arrs = [square_array(size)]
    if rot:
        for i in range(1, arrs[0].shape[0]-1):
            a = np.zeros_like(arrs[0])
            a[(i, -1, 0, -1-i), (0, i, -1-i, -1)] = 1
            arrs.append(a)
        # for a in arrs:
        #     utils.show(a)

    count = 0
    for arr_match in arrs:
        count += (sig.convolve(arr_match, arr, mode='valid') == 4).sum()
    return count

def count_all_squares(arr: np.array, rot:bool=False) -> int:
    return int(sum(count_squares(i, arr, rot) for i in range(1, arr.shape[0]+1)))

if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().splitlines()

    arr = (np.array([list(x) for x in text]) == '#').astype(int)
    # utils.show(arr)

    pone = count_all_squares(arr)
    print(f"AOC {year} day {day}  Part One: {pone}")

    ptwo = count_all_squares(arr, rot=True)
    print(f"AOC {year} day {day}  Part Two: {ptwo}")
