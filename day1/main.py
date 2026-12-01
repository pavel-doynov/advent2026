f = open("day1/input.txt")


def part1():
    dict = {}
    for l in f:
        if l in dict.keys():
            dict[l] += 1
        else:
            dict[l] = 1

    answer = 1
    for i in range(3):
        answer *= int(max(dict, key=dict.get))
        dict.pop(max(dict, key=dict.get))
    print(answer)

# part1()

def part2():
    dict = {}
    for l in f:
        if l in dict.keys():
            dict[l] += 1
        else:
            dict[l] = 1

    answer = 1
    for i in range(3):
        answer *= int(min(dict, key=dict.get))
        dict.pop(min(dict, key=dict.get))
    print(answer)

part2()