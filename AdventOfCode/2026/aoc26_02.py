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
text0 = """rybryb"""
# text0 = """groovyyoyo"""
# text0 = """rybryb"""
# text0 = """rybryb"""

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

    ptwo = 0
    positions_2 = dict(zip(*np.unique(list(program[1:]), return_counts=True)))

    p = 'r'
    for i in range(sum(positions_2.values())):
        if sum(positions_2.values()) == 0:
            break

        # print(i, p, positions_2)
        p_next = ''

        if positions_2[p] > 0:
            ptwo += distances[(p, p)] * positions_2[p]
            positions_2[p] = 0
            continue

        for k in distances.keys():
            if k[0] != p or k[1] == p:
                continue

            if k[1] not in positions_2:
                continue

            # print(k[1])
            if positions_2[k[1]] > 0:
                if not p_next or distances[k] > distances[(p, p_next)]:
                    p_next = k[1]
        if not p_next:
            raise ValueError(p_next)
        ptwo += distances[(p, p_next)]
        p = p_next
        positions_2[p] -= 1


    print(f"AOC {year} day {day}  Part Two: {ptwo}")
