# Advent of Code
year = 2026
day = 8

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic

text0 = """Seed: abcde
Password start: 60
Password length: 8"""
text1 = aocd.get_data(day=day, year=year)

def parse(instructions):
    seed, start, length = '', 0, 0
    for line in instructions:
        if line.startswith('Seed: '):
            seed = line[6:]
            continue
        if line.startswith('Password start: '):
            start = int(line[16:])
            continue
        if line.startswith('Password length: '):
            length = int(line[17:])

    return seed, start, length

def solve(seed, start, length):
    string = seed
    i = 1
    while len(string) < (start + length):
        string += string[i-1:2*i-1][::-1]
        i += 1
        # ic(string)
    return string[start-1:start+length-1]

if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().splitlines()

    seed, start, length = parse(text)
    pone = solve(seed, start, length)

    print(f"AOC {year} day {day}  Part One: {pone}")

    ptwo = solve(seed, start + 100000000000000, length)
    print(f"AOC {year} day {day}  Part Two: {ptwo}")
