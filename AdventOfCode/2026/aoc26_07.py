# Advent of Code
year = 2026
day = 7

import numpy as np
import aocd
import os
import utils
from pprint import pprint
from icecream import ic
import matplotlib.pyplot as plt


text0 = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
text1 = aocd.get_data(day=day, year=year)
ic()

def trace(node, instructions):
    trace_list = [node]
    results = set()
    while True:
        n = trace_list.pop(0)
        inst = nodes[node]
        results.add(inst)
        if ' is between ' in inst:
            rest = inst.split(' is between ')
            a, b = rest.split(' and ')
            trace_list.append(a)
            trace_list.append(b)



def proc(instructions):
    nodes = dict()

    counter = 0
    while instructions:
        l = len(instructions)
        for i, line in enumerate(instructions[::-1]):
            if ' is at ' in line:
                ic(line)
                node, pos = line.split(' is at ')
                pos = np.array(pos.split(','), dtype=int)
                nodes[node] = pos
                instructions.remove(line)
                continue

            if ' is between ' in line:
                node, pos = line.split(' is between ')
                a, b = pos.split(' and ')
                if a in nodes and b in nodes:
                    ic(line)
                    ic(nodes[a], nodes[b])
                    pos = (nodes[a] + nodes[b])//2
                    nodes[node] = pos
                    instructions.remove(line)
                    continue

                if node in nodes and a in nodes:
                    ic(line)
                    ic(nodes[node], nodes[a])
                    pos = 2 * nodes[node] - nodes[a]
                    nodes[b] = pos
                    instructions.remove(line)
                    continue

                if node in nodes and b in nodes:
                    ic(line)
                    ic(nodes[node], nodes[b])
                    pos = 2 * nodes[node] - nodes[b]
                    nodes[a] = pos
                    instructions.remove(line)
                continue

            node, pos = line.split(' is ')
            pos, b = pos.split(' from ')
            if b in nodes:
                ic(line)
                pos = np.array(pos.split(','), dtype=int)
                ic(pos, nodes[b])
                nodes[node] = pos + nodes[b]
                instructions.remove(line)
                continue

            if node in nodes:
                ic(line)
                pos = np.array(pos.split(','), dtype=int)
                ic(pos, nodes[node])
                nodes[b] = -pos + nodes[node]
                instructions.remove(line)
                continue


        if l == len(instructions):
            counter += 1

        if counter == 10:
            break

    return nodes, instructions


if __name__ == '__main__':
    pone = ''
    ptwo = ''

    text = text1
    text = text.strip().splitlines()

    nodes, instructions = proc(text)

    pone = ','.join(nodes['SHOVEL'].astype(str).tolist())
    print(f"AOC {year} day {day}  Part One: {pone}")

    values = set(tuple(pos.tolist()) for pos in nodes.values())

    for pos in values:
        for offset in ((1,1), (1,-1), (-1,1), (-1,-1)):
            _pos = tuple((np.array(pos) + offset).tolist())
            print(pos, _pos)
            if _pos not in values:
                break
        print(pos)

    vals = list(values)
    offset = np.array(vals).min(axis=0)
    arr = np.zeros((np.array(vals).max(axis=0)-offset+1000).tolist(), dtype=int)

    for v in vals:
        arr[tuple((np.array(v)-offset).tolist())] = 1

    for row in range(arr.shape[0]):
        if arr[row].all():
            arr[row] = 0

    plt.imshow(arr, cmap='gray')
    plt.show()



    print(f"AOC {year} day {day}  Part Two: {ptwo}")
