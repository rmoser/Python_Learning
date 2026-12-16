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

text2 = '''
################
#@...#@...#@...#
####.##.######.#
#S...#S...#S...#
################
'''

def solve1(arr):
    start = list(zip(*np.array(np.where(arr == '@')).tolist()))
    end = list(zip(*np.array(np.where(arr == 'S')).tolist()))

    paths = []
    path_solutions = {}
    for s in start:
        p, d = utils.valid_path(arr, s, end)
        path_solutions[s] = p
    return path_solutions

def solve2(arr):
    start = tuple(list(zip(*np.array(np.where(arr == '@')).tolist())))
    end = tuple(list(zip(*np.array(np.where(arr == 'S')).tolist())))
    paths = [[start]]
    def is_solution(pos):
        return pos == end

    directions = [np.array([1, 0]), np.array([-1,0]), np.array([0,1]), np.array([0,-1])]
    def move(pos, direction):
        new_pos = []
        for p in pos:
            _p = tuple((p + directions[direction]).tolist())
            if arr[_p] != 1:
                new_pos.append(_p)
            else:
                new_pos.append(p)
        return tuple(new_pos)

    while True:
        _path = paths.pop(0)
        ic(len(_path))
        pos = _path[-1]
        for d in range(4):
            new_pos = move(pos, d)
            if new_pos not in _path:
                new_path = _path + [new_pos]
                paths.append(new_path)
                if is_solution(new_pos):
                    # print('solved')
                    return new_path




def parse(maze_text):
    arr = np.array([list(line) for line in maze_text.splitlines()]).astype(object)
    arr[np.where(arr == '.')] = 0
    arr[np.where(arr == '#')] = 1
    return arr

if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text0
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

    solution = solve2(arr)

    print(f"AOC {year} day {day}  Part Two: {ptwo}")
