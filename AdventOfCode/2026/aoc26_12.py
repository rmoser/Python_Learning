# Advent of Code
year = 2026
day = 12

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic
import itertools as it

text0 = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""
text1 = aocd.get_data(day=day, year=year)

def parse(instructions):
    rooms = dict()
    instructions = instructions.strip().split('\n\n\n')
    for room in instructions:
        room = room.strip().split('\n\n')
        room_name = ''
        room_recursive = np.zeros((5,5), dtype=str)
        room_mundane = np.zeros((5,5), dtype=str)
        for line in room:
            if line.startswith('Room'):
                room_name = line[6]
                continue
            if '#' in line and '.' in line:
                room_mundane = (np.array([list(x) for x in line.splitlines()])=='#').astype(int)
                continue
            room_recursive = np.array([list(x) for x in line.splitlines()])

        rooms[room_name] = (room_recursive, room_mundane)

    return rooms

def solve_maze_mundane(arr):
    size = arr.shape[0]
    exits = np.where(arr == 0)
    exits = tuple(p for p in zip(exits[0].tolist(), exits[1].tolist()) if p[0] in (0, size-1) or p[1] in (0, size-1))
    net = dict()
    for exit in exits:
        net[exit] = dict()
    for s, e in it.combinations(exits, 2):
        walk = utils.valid_path(arr, s, e)
        distance = len(walk[0])-1
        net[s][e] = distance
        net[e][s] = distance
    return net


if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text0
    text = text.strip()
    rooms = parse(text)

    utils.show(rooms['T'][0])
    utils.show(rooms['T'][1])

    network = solve_maze_mundane(rooms['T'][1])

    print(f"AOC {year} day {day}  Part One: {pone}")

    print(f"AOC {year} day {day}  Part Two: {ptwo}")
