# Advent of Code
year = 2026
day = 9

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic

text0 = """...#..
......
F...F.
L..7..
......
...#.."""

text0 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

text1 = aocd.get_data(day=day, year=year)

text3 = """F-7
|#|
L-J"""

def score(arr):
    a = np.zeros_like(arr, dtype=int)
    b = np.zeros_like(arr, dtype=int)
    a[:,:] = (arr=='|').astype(int) * 2 + (arr=='-').astype(int)*3 + (arr=='F').astype(int)*5 + (arr=='7').astype(int)*7 + (arr=='L').astype(int)*11 + (arr=='J').astype(int)*13
    b[:,0] = range(1, b.shape[0]+1)
    for col in range(1, b.shape[1]):
        b[:,col] = b[:,col-1] + 1000

    return (a*b).sum()

def proc(arr, mode=1):
    row_max, col_max = arr.shape
    iters = 0
    continue_flag = True
    while continue_flag:
        iters += 1
        ic(iters)
        continue_flag = False
        for row in range(arr.shape[0]):
            for col in range(arr.shape[1]):
                if arr[row,col] != '.':
                    continue

                # moves is ordered: Up Down Left Right
                moves = np.zeros(4, dtype=int)
                if row > 0 and arr[row-1,col] in ('.', '7', 'F','|'):
                    moves[0] = 1
                if row < row_max-1 and arr[row+1,col] in ('.', 'J', 'L', '|'):
                    moves[1] = 1
                if col > 0 and arr[row,col-1] in ('.', 'L', 'F', '-'):
                    moves[2] = 1
                if col < col_max-1 and arr[row,col+1] in ('.', 'J', '7', '-'):
                    moves[3] = 1
                if moves.sum() == 2:
                    if moves[0]:
                        if moves[1]:
                            arr[row,col] = '|'
                        elif moves[2]:
                            arr[row,col] = 'J'
                        elif moves[3]:
                            arr[row,col] = 'L'
                    elif moves[1]:
                        if moves[2]:
                            arr[row,col] = '7'
                        elif moves[3]:
                            arr[row,col] = 'F'
                    elif moves[2] and moves[3]:
                        arr[row,col] = '-'
                    continue_flag = True
                    continue

                # Connects from up
                if row > 0 and arr[row-1,col] in ('|', '7', 'F'):
                    # To left
                    if col > 0 and arr[row,col-1] in ('-', 'F', 'L'):
                        arr[row, col] = 'J'
                        continue_flag = True
                        continue
                    # To right
                    if col < col_max-1 and arr[row,col+1] in ('-', '7', 'J'):
                        arr[row, col] = 'L'
                        continue_flag = True
                        continue
                    # To down
                    if row < row_max-1 and arr[row+1, col] in ('|', 'J', 'L'):
                        arr[row, col] = '|'
                        continue_flag = True
                        continue

                # Connects from left
                if col > 0 and arr[row, col-1] in ('-', 'L', 'F'):
                    # To up
                    if row > 0 and arr[row-1,col] in ('|', '7', 'F'):
                        arr[row, col] = 'J'
                        continue_flag = True
                        continue
                    # To down
                    if row < row_max-1 and arr[row+1, col] in ('|', 'L', 'J'):
                        arr[row, col] = '7'
                        continue_flag = True
                        continue
                    # To right
                    if col < col_max-1 and arr[row, col+1] in ('-', 'J', '7'):
                        arr[row, col] = '-'
                        continue_flag = True
                        continue

                # Connects from right
                if col < col_max-1 and arr[row, col+1] in ('-', '7', 'J'):
                    # To up
                    if row > 0 and arr[row-1,col] in ('|', '7', 'F'):
                        arr[row, col] = 'L'
                        continue_flag = True
                        continue
                    # To left
                    if col > 0 and arr[row, col-1] in ('-', 'L', 'F'):
                        arr[row, col] = '-'
                        continue_flag = True
                        continue
                    # To down
                    if row < row_max-1 and arr[row+1, col] in ('|', 'L', 'J'):
                        arr[row, col] = 'F'
                        continue_flag = True
                        continue

                # Connects from down
                if row < row_max-1 and arr[row+1, col] in ('|', 'L', 'J'):
                    # To up
                    if row > 0 and arr[row-1,col] in ('|', '7', 'F'):
                        arr[row, col] = '|'
                        continue_flag = True
                        continue
                    # To left
                    if col > 0 and arr[row, col-1] in ('-', 'L', 'F'):
                        arr[row, col] = '7'
                        continue_flag = True
                        continue
                    # To right
                    if col < col_max-1 and arr[row, col+1] in ('-', '7', 'J'):
                        arr[row, col] = 'F'
                        continue_flag = True
                        continue

                if mode == 2:
                    pass

    return arr


if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text0
    text = text.strip().splitlines()

    arr = np.array([list(x) for x in text])

    arr = proc(arr)
    pone = score(arr)
    utils.show(arr)
    print(f"AOC {year} day {day}  Part One: {pone}")

    print(f"AOC {year} day {day}  Part Two: {ptwo}")
