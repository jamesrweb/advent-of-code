from collections import defaultdict
from typing import Dict

type Scores = Dict[str, int]


def optimise_program(program: str) -> str:
    counts = defaultdict(int)

    for instruction in program:
        current = counts.get(instruction, 0)

        counts[instruction] = current + 1

    rs = "r" * counts.get("r", 0)
    os = "o" * counts.get("o", 0)
    ys = "y" * counts.get("y", 0)
    gs = "g" * counts.get("g", 0)
    bs = "b" * counts.get("b", 0)
    vs = "v" * counts.get("v", 0)

    return "".join([rs, vs, bs, gs, ys, os])


def solve(waypoints: str, program: str) -> int:
    pointer, difference = 0, 0
    differences = []

    for instruction in program:
        remaining = waypoints[pointer:]

        if remaining.find(instruction) == -1:
            continue

        while True:
            if pointer >= len(waypoints) - 1:
                break

            pointer = pointer + 1
            difference = difference + 1

            next = waypoints[pointer]

            if next == instruction:
                differences.append(difference)
                difference = 0
                break

    return sum(differences)


with open("input.txt", "r") as f:
    pattern = "roygbv"
    waypoints = pattern * 1078
    program = f.read()

    print(f"part_one: {solve(waypoints, program)}")
    print(f"part_two: {solve(waypoints, optimise_program(program))}")
