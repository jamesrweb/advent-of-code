def optimise_program(program: str) -> str:
    """
    Attempt to rewrite the given program into an optimised form.

    Every instruction is counted and the program is rebuilt with the instructions grouped by kind in a fixed order.

    The order derives from the repeating waypoint pattern as an expression of the distance from red (r):

    - red (r) sits at distance 6 from itself.
    - orange (o) sits at distance 1 from red.
    - yellow (y) sits at distance 2 from red.
    - green (g) sits at distance 3 from red.
    - blue (b) sits at distance 4 from red.
    - violet (v) sits at distance 5 from red.

    Example optimised programs:

    - The program "rybryb" becomes "rrbbyy".
    - The program "vrvbvg" becomes "rvvvbg".
    - The program "groovyyoyo" becomes "rvgyyyoooo".
    - The program "roygbvroygbvroygbv" becomes "rrrvvvbbbgggyyyooo".

    Args:
        program: The program of instructions to be optimised.

    Returns:
        The optimised program.
    """
    counts = dict()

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
    """
    Attempt to calculate the total distance travelled through the waypoints for the given program.

    A pointer advances through the waypoints only as far as needed to reach the next occurrence of each instruction, and the distances travelled in each step are subsequently summed.

    Args:
        waypoints: The sequence of waypoints to travel through.
        program: The program of instructions to follow.

    Returns:
        The total distance travelled across all matched waypoints.
    """
    pointer, difference = 0, 0
    differences = []

    for instruction in program:
        remaining = waypoints[pointer:]

        if remaining.find(instruction) == -1:
            continue

        while True:
            if pointer >= len(waypoints) - 1:
                break

            pointer += 1
            difference += 1
            next_instruction = waypoints[pointer]

            if next_instruction == instruction:
                differences.append(difference)
                difference = 0
                break

    return sum(differences)


with open("input.txt") as f:
    program = f.read()
    optimised_program = optimise_program(program)
    waypoints = "roygbv" * 1078

    print(f"part_one: {solve(waypoints, program)}")
    print(f"part_two: {solve(waypoints, optimised_program)}")
