def find_top_two_scores(arr):
    first_highest = float('-inf')
    second_highest = float('-inf')

    for score in arr:
        if score > first_highest:
            second_highest = first_highest
            first_highest = score
        elif score > second_highest and score < first_highest:
            second_highest = score

    return [first_highest, second_highest]


# Main part
my_array = [84, 85, 86, 87, 85, 90, 85, 83, 23, 45, 84, 1, 2, 0]
result = find_top_two_scores(my_array)
print(result)
