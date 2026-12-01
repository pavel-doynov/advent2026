f = open("day1/input.txt")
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