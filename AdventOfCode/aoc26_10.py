# Advent of Code
year = 2026
day = 10

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic

text0 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""
text1 = aocd.get_data(day=day, year=year)

def solve1(arr):
    start = list(zip(*np.array(np.where(arr == '@')).tolist()))
    end = list(zip(*np.array(np.where(arr == 'S')).tolist()))

    paths = []
    path_solutions = {}
    for s in start:
        p, d = utils.valid_path(arr, s, end)
        path_solutions[s] = p
    return path_solutions

def parse(maze_text):
    arr = np.array([list(line) for line in maze_text.splitlines()]).astype(object)
    arr[np.where(arr == '.')] = 0
    arr[np.where(arr == '#')] = 1
    return arr

if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().split('\n\n')

    results = []
    for maze in text:
        arr = parse(maze)
        paths = solve1(arr)
        p = []
        for _p in paths.values():
            p += _p
        utils.show(arr, path=p)
        results.append(sum((len(x)-1 for x in paths.values())))

    pone = np.prod(results)

    print(f"AOC {year} day {day}  Part One: {pone}")

    print(f"AOC {year} day {day}  Part Two: {ptwo}")
