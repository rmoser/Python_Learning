# Advent of Code
year = 2026
day = 4

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic
import functools


text0 = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""
text1 = aocd.get_data(day=day, year=year)

@functools.cache
def barcode(string) -> str:
    string_arr = np.array(list(string))
    uniques = np.unique(string_arr)

    lo = len(uniques) - (1 if '?' in string else 0)
    hi = len(string)

    if lo == 0: # Oops, all wildcards!
        return '?'

    if lo == 1:  # Only one character is easy
        return uniques[(uniques != '?').argmax()]

    for length in range(lo, hi+1):
        arr = np.full(length, '?')
        error = False
        for i in np.where(string_arr != '?')[0]:
            _i = i % length
            if arr[_i] == '?':
                arr[_i] = string[i]
                continue
            if arr[_i] == string[i]:
                continue
            error = True
            break
        if not error:
            return ''.join(arr)

    return ''

if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().splitlines()
    unique_strings = np.unique(text, return_counts=True)


    counts = {}
    ans = {}
    for string in unique_strings[0]:
        ans[string] = barcode(string)
        counts[string] = len(ans[string])

        # print(string, ans[string], counts[string])

    pone = sum((counts[string] * n for string, n in zip(*unique_strings)))

    print(f"AOC {year} day {day}  Part One: {pone}")

    string_ptwo = ''.join(text)
    ptwo = len(barcode(string_ptwo))
    print(f"AOC {year} day {day}  Part Two: {ptwo}")
