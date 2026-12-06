# Advent of Code
year = 2026
day = 6

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic

text0 = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
text1 = aocd.get_data(day=day, year=year)

def check(arr):
    shape = np.array(arr.shape)
    return (shape > (56, 59)).all() and arr[47,30] == 1 and arr[29,59] == 2 and arr[56,35] == 3

if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().splitlines()

    nodes = dict()
    for line in text:
        a, rest = line.split('-')
        rest = rest.split(',')
        a = int(a)
        if a not in nodes:
            nodes[a] = list()
        for b in rest:
            b = int(b)
            if b not in nodes:
                nodes[b] = list()
            nodes[a].append(b)
            nodes[b].append(a)

    d = int(np.sqrt(len(nodes)))

    arr = np.zeros((d, d), dtype=int)
    corners = [node for node in nodes if len(nodes[node])==2]
    edges = [node for node in nodes if len(nodes[node])==3]
    tiles = [node for node in nodes if len(nodes[node])==4]

    corner_nw = corners[0]
    arr[0,0] = corner_nw
    arr[1,0] = nodes[corner_nw][0]
    arr[0,1] = nodes[corner_nw][1]

    corners.remove(corner_nw)
    edges.remove(arr[1,0])
    edges.remove(arr[0,1])

    for i in range(arr.shape[1]):
        if not arr[0, i]:
            prev = arr[0, i - 1]
            for node in nodes[prev]:
                if node != prev and node in edges or node in corners:
                    arr[0, i] = node
                    if node in edges:
                        edges.remove(node)
                    elif node in corners:
                        corners.remove(node)
                    break
        if not arr[i, 0]:
            prev = arr[i-1, 0]
            for node in nodes[prev]:
                if node != prev and node in edges or node in corners:
                    arr[i, 0] = node
                    if node in edges:
                        edges.remove(node)
                    elif node in corners:
                        corners.remove(node)
                    break


    for row in range(1, arr.shape[0]):
        for i in range(arr.shape[1]):
            if arr[row, i]:
                continue
            neighbors = (arr[row, i - 1], arr[row - 1, i])
            for node in set(nodes[neighbors[0]]) & set(nodes[neighbors[1]]):
                if node in edges or node in corners or node in tiles:
                    arr[row, i] = node
                    if node in edges:
                        edges.remove(node)
                    elif node in corners:
                        corners.remove(node)
                    elif node in tiles:
                        tiles.remove(node)
                    break

    center = arr[tuple(np.array(arr.shape)//2)]
    pone = center

    print(f"AOC {year} day {day}  Part One: {pone}")

    for i in range(4):
        start = np.array(np.where(arr == 1)).flatten()
        offset = start - (47, 30)
        if (np.array(offset) < 0).all():
            _arr = np.zeros(tuple(np.array(arr.shape) - offset), dtype=int)
            _arr[-offset[0]:arr.shape[0] - offset[0], -offset[1]:arr.shape[1] - offset[1]] = arr

            if check(_arr):
                arr = _arr
                break


        arr = arr[:,::-1]

        start = np.array(np.where(arr == 1)).flatten()
        offset = start - (47, 30)

        if (np.array(offset) < 0).all():
            _arr = np.zeros(tuple(np.array(arr.shape) - offset), dtype=int)
            _arr[-offset[0]:arr.shape[0] - offset[0], -offset[1]:arr.shape[1] - offset[1]] = arr

            if check(_arr):
                arr = _arr
                break
        arr = np.rot90(arr)

    ptwo = tuple(np.array(np.where(arr==2026)).flatten().tolist())
    print(f"AOC {year} day {day}  Part Two: {ptwo}")
