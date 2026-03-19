# You are given a 2D list (accounts) where:
# - Each row represents a customer
# - Each column represents money in a specific bank

# Goal:
# Find the maximum total wealth among all customers

# Approach:
# 1. For each customer (row), calculate the sum of all bank balances
# 2. Compare each customer's total wealth
# 3. Return the maximum wealth found

from typing import List

class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        wealth = []
        
        for i in accounts:
            total = 0
            for j in range(len(i)):
                total += i[j]
            wealth.append(total)
        
        return max(wealth)