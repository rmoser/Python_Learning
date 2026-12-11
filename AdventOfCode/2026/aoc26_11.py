# Advent of Code
year = 2026
day = 11

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic

text0 = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""
text1 = aocd.get_data(day=day, year=year)

def proc(instructions, val):
    for line in instructions:
        line = line[6:]  # Drop 'acc = ' prefix
        if ' if ' in line:
            line, cond = line.split(' if ')
            cond = cond.split(' ')
            op = cond[1]
            v = int(cond[2])
            if op == '>' and val <= v:
                continue
            if op == '<' and val >= v:
                continue

        a, op, b = line.split(' ')
        a = val if a == 'acc' else int(a)
        b = val if b == 'acc' else int(b)
        if op == '+':
            val = a + b
        else:
            val = a - b

    return val





if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().splitlines()

    pone = proc(text, 2026)

    print(f"AOC {year} day {day}  Part One: {pone}")

    print(f"AOC {year} day {day}  Part Two: {ptwo}")
