# Advent of Code
year = 2026
day = 2

import numpy as np
import aocd
import itertools as it
import os
import utils
from pprint import pprint
from icecream import ic

text0 = """obbvb"""
text1 = aocd.get_data(day=day, year=year)

if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().splitlines()

    positions = dict(zip(list('roygbv'), list(range(6))))
    distances = {}
    for a, b in it.product(positions.keys(), repeat=2):
        d = positions[b] - positions[a]
        if d < 1:
            d += 6
        distances[(a, b)] = d

    program = 'r'+ text[0]

    moves = []
    for a, b in it.pairwise(program):
        moves.append(distances[(a, b)])

    # print(moves)
    pone = sum(moves)

    print(f"AOC {year} day {day}  Part One: {pone}")

    print(f"AOC {year} day {day}  Part Two: {ptwo}")
