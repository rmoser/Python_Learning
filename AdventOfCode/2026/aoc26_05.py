# Advent of Code
year = 2026
day = 5

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic
import itertools as it

text0 = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

text1 = aocd.get_data(day=day, year=year)

def proc(button_list):
    def lambda_mult(c):
        return lambda x: str(int(x) * c)
    def lambda_div(c):
        return lambda x: str(int(x) // c)
    def lambda_num(c):
        return lambda x: str(x + c) if x != '0' else str(c)
    def lambda_repl(a, b):
        return lambda x: x.replace(a, b)


    result = dict()
    for button in button_list:
        if '*' in button:
            b = int(button[2:-1])
            result[button] = lambda_mult(b)
            continue

        if '/' in button:
            b = int(button[2:-1])
            result[button] = lambda_div(b)
            continue

        if '->' in button:
            a, b = button[1:-1].split('->')
            result[button] = lambda_repl(a, b)
            continue

        if button == '[oct]':
            result[button] = lambda x: oct(int(x))[2:]
            continue

        if button == '[bksp]':
            result[button] = lambda x: x[:-1] if len(x) > 1 else '0'
            continue

        a = button[1:-1]
        result[button] = lambda_num(a)

    return result


if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().splitlines()

    buttons = text[0].split(' ')
    funcs = proc(buttons)

    results = set()
    for a, b, c in it.product(funcs, repeat=3):
        r = int(funcs[c](funcs[b](funcs[a]('0'))))
        results.add(r)

    pone = sum(results)

    print(f"AOC {year} day {day}  Part One: {pone}")

    results = set()
    values = set('0')

    while len(values):
        results |= values
        new_values = set()
        for f in funcs:
            for v in list(values):
                n = funcs[f](v)
                if len(n) <= 4:
                    new_values.add(n)

        if new_values - results:
            results |= new_values
            values = new_values
        else:
            values = set()

    ptwo = sum(int(x) for x in results)

    print(f"AOC {year} day {day}  Part Two: {ptwo}")
