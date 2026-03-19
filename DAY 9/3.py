# You have been given an array A of size
#  N consisting of positive integers.
# You need to find and print the product
#  of all the number in this array Modulo (10^9 + 7).

n = int(input())
arr = list(map(int, input().split()))

mod = 10**9 + 7
result = 1

for num in arr:
    result = (result * num) % mod

print(result)