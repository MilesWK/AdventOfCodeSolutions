from collections import Counter

file = open("C:/Users/Miles/OneDrive/Documents/GitHub/AdventOfCodeSolutions/Day 1/input.txt", "r")
ids = []

for line in file:
    ids.append(line.strip())

counts = Counter(ids) 

print(counts)

print(530 * 575 * 425) # Top 3
print (977 * 767 *380) # bottom 3