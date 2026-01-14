# Using a dictionary to store country names and their populations
country_population = {}

# Add (insert) key-value pairs to the dictionary
country_population["India"] = 145
country_population["USA"] = 33
country_population["China"] = 140

print("Country Population:", country_population)

# Update population of a country
country_population["India"] = 146  # India population updated to 146
print("Updated Country Population:", country_population)

# Check if a key is present in the dictionary
if "China" in country_population:
    print("China is present in the dictionary")
else:
    print("China is not present in the dictionary")

# Access the value of a particular key
print("Population of China:", country_population.get("China"))  # 140
print("Population of Brazil:", country_population.get("Brazil"))  # None (key doesn't exist)
