# Problem: Find the maximum profit from buying and selling a stock once
# Approach:
# 1. Track the minimum price seen so far
# 2. Track the maximum profit possible
# 3. For each price, update min price and calculate profit if we sell today

def max_profit(prices):
    # Initialize min_price to a very large number
    min_price = float('inf')
    max_profit = 0

    # Loop through each price
    for price in prices:
        # Update min_price if current price is smaller
        if price < min_price:
            min_price = price
        # Calculate profit if sold today and update max_profit
        elif price - min_price > max_profit:
            max_profit = price - min_price

    return max_profit


# Example usage
prices = [7, 1, 5, 3, 6, 4]
profit = max_profit(prices)
print("Max Profit:", profit)  # Output: 5
