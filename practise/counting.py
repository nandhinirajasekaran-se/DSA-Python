def frequency_count(s):
    from collections import Counter
    counts = Counter(s)
    for char in s:
        if counts[char] ==1:
            return char

    return None

print(frequency_count("swiss"))