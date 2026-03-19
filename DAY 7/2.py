# Problem:
# You are given an array A of size N and an integer K.
# You need to rotate the array to the RIGHT by K steps.

# What is right rotation?
# In right rotation, elements from the end of the array
# move to the beginning.


t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))
    
    k = k % n
    result = arr[-k:] + arr[:-k]
    
    print(*result)