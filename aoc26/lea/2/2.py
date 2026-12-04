from collections import Counter

waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

with open("2-input.txt") as file:
    program = file.read()


def part1(program, waypoints):
    si = waypoints.find("r") + 1  # start position is 'r'

    counter = 0
    while len(program) > 0:
        for char in waypoints[si:]:
            # print(program, counter)
            if len(program) == 0:
                break
            if char == program[0]:
                program = program[1:]
            counter += 1
        si = 0

    print("part 1:", counter)


def part2(program, waypoints):
    si = waypoints.find("r") + 1  # start position is 'r'
    amounts = Counter(program)

    counter = 0
    while amounts:
        i = si
        while i < len(waypoints):
            if not amounts:
                break

            next_amounts = {key: 0 for key in amounts}
            for key, value in amounts.items():
                ni = waypoints.find(key, i) - (i - 1)
                if waypoints.find(key, i) == -1:
                    ni = waypoints.find(key, 0) + len(waypoints[i:])
                next_amounts[key] = ni

            max_key = max(next_amounts, key=next_amounts.get)

            amounts[max_key] -= 1
            if amounts[max_key] == 0:
                del amounts[max_key]

            if waypoints.find(max_key, i) == -1:
                ni = waypoints.find(max_key, 0)
                distance = len(waypoints) - i + ni + 1
            else:
                ni = waypoints.find(max_key, i)
                distance = ni - i + 1

            counter += distance
            i = ni + 1
            if i == len(waypoints):
                i = 0
        si = i

    print("part 2:", counter)


part1(program, waypoints)
part2(program, waypoints)
