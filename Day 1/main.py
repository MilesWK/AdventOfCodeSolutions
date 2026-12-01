from collections import Counter

file = open("input.txt", "r")
ids = []

for line in file:
    ids.append(line.strip())

counts = Counter(ids) 

print(counts)

print(530 * 575 * 425) # Top 3
print (977 * 767 *380) # bottom 3