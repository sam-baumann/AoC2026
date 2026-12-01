from functools import reduce
with open("inputs/01.txt") as f:
    numbers = [int(x) for x in f.readlines()]

freq_map = {}
for number in numbers:
    freq_map[number] = freq_map.get(number, 0) + 1

ordered_list = list(reversed(sorted(freq_map.keys(), key=lambda x: freq_map[x])))

print(reduce(lambda acc, x: acc * x, ordered_list[:3]))
print(reduce(lambda acc, x: acc * x, ordered_list[-3:]))