def find_repeating_numbers(n,arr):
    seen = set()
    repeating_number =[]

    for num in arr:
        if num in seen:
            repeating_number.append(num)
            if len(repeating_number) == 2:
                break
        else:
            seen.add(num)

    return repeating_number

print(find_repeating_numbers(4, [1, 2, 1, 3, 4, 3]))  # Output: [1, 3]
print(find_repeating_numbers(2, [1, 2, 2, 1]))