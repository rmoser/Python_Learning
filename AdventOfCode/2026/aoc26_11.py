# Advent of Code
year = 2026
day = 11

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic
import pandas as pd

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

def search(start, text):
    start_val = proc(text, start)
    if start_val == 2026:
        if proc(text, start+1) != 2026:
            return start+1
        step = 1
        end_val = 2026
        while end_val == 2026:
            step *= 10
            end = start + step
            end_val = proc(text, end)

        return search(end - step // 10, text)

    else:  # start_val != 2026
        if proc(text, start+1) == 2026:
            return start+1
        step = 1
        end_val = start_val
        count = 0
        while end_val != 2026:
            count += 1
            end = start + step * count
            end_val = proc(text, end)

            if count == 1000:
                count = 1
                step *= 10

        return search(end - step // 10, text)







if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text0
    text = text.strip().splitlines()

    pone = proc(text, 2026)
    print(f"AOC {year} day {day}  Part One: {pone}")

    # start = -40869574085419
    # step = 1
    # n = 10000
    # data = np.zeros((n, 2))
    # for i in range(n):
    #     idx = start+i*step
    #     data[i] = [idx, proc(text, idx)]
    #
    # df = pd.DataFrame(data)
    # df.to_csv(r'C:\Temp\out.csv')

    search(0, text)
    print(f"AOC {year} day {day}  Part Two: {ptwo}")
