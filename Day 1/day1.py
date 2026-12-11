nums = []
dict = {}

with open ("Day 1/input.txt", "r") as file:
    for line in file:
        line = line.strip()
        nums.append(int(line))

for num in nums:
    if num in dict:
        dict[num] += 1
    else:
        dict[num] = 1

def find_max():
    max_key = 0
    max_count = 0
    for item in dict:
        if dict[item] > max_count:
            max_key = item
            max_count = dict[item]
    return max_key

def find_min():
    min_key = 0
    min_count = 100
    for item in dict:
        if dict[item] < min_count:
            min_key = item
            min_count = dict[item]
    return min_key


key1 = find_max()
del dict[key1]
key2 = find_max()
del dict[key2]
key3 = find_max()
del dict[key3]

answer = key1 * key2 * key3
print(answer)

key4 = find_min()
del dict[key4]
key5 = find_min()                 
del dict[key5]
key6 = find_min()
del dict[key6]

answer = key4 * key5 * key6
print(answer)