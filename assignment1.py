def first_non_repeating(s):
    # Count frequency of each character
    frequency = {}

    for char in s:
        frequency[char] = frequency.get(char, 0) + 1

    # Find the first character that appears once
    for char in s:
        if frequency[char] == 1:
            return char

    return -1


# Input
s = input()

# Output
print(first_non_repeating(s))