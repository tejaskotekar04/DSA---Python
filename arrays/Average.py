num_days = int(input("How many days temperature? "))

total = 0
for i in range(1, num_days + 1):
    temp = int(input(f"Day {i}'s high temp: "))
    total += temp

average = total / num_days

print()
print("Average Temp =", average)
