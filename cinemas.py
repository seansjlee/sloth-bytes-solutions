from typing import List

def maximumSeating(seats: List[int]) -> int:
    n = len(seats)
    blocked = seats[:]
    for i in range(n):
        if seats[i] == 1:
            for j in range(max(0, i-2), min(n, i+3)):
                blocked[j] = 1
    res = 0
    for i in range(n):
        if blocked[i] == 0:
            res += 1
            for j in range(max(0, i-2), min(n, i+3)):
                blocked[j] = 1
    return res

# Test cases
print(maximumSeating([0, 0, 0, 1, 0, 0, 1, 0, 0, 0]))
print(maximumSeating([0, 0, 0, 0]))
print(maximumSeating([1, 0, 0, 0, 0, 1]))
print(maximumSeating([0, 0, 0, 1, 0, 0, 1, 0, 0, 0]))
print(maximumSeating([0, 0, 0, 0, 0, 0, 0, 0, 0, 0]))
