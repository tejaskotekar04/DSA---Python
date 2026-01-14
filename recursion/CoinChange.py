# Recursive function to count ways to make sum using coins
def count_ways(coins, n, total):
    # Base case: if total is 0, one valid way (use no coins)
    if total == 0:
        return 1
    # If total is negative or no coins left, no solution
    if total < 0 or n <= 0:
        return 0
    # Two options:
    # 1. Exclude the last coin
    # 2. Include the last coin (subtract its value from total)
    return count_ways(coins, n-1, total) + count_ways(coins, n, total - coins[n-1])


# --------- Input Handling ---------
N = int(input("Enter number of coins: "))
coins = list(map(int, input("Enter coin denominations: ").split()))
M = int(input("Enter target sum: "))

# Call the recursive function
ways = count_ways(coins, N, M)
print("Number of ways:", ways)
