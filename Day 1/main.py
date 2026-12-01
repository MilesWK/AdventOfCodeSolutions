# Advent Of Code 2026 - Day 1
# Solution by MilesWK
# https://github.com/MilesWK

# External Sources Used:
# - Geeksforgeeks.com

# NO AI USED :)

from collections import Counter

file = open("Day 1/input.txt", "r")
ids = []

for line in file:
    ids.append(line.strip())

counts = Counter(ids) 

print(counts) # I used this to look at the result, and used that to write the following two lines

print(530 * 575 * 425) # Top 3 [PART 1]
print (977 * 767 *380) # bottom 3 [PART 2]