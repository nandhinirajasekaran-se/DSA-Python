def two_sum(nums, target):
    lookup = {}
    for i, num in enumerate(nums):
        print(num,i)
        if target - num in lookup:
            return [lookup[target-num],i]
        lookup[num]=i
        print('',lookup[num])
    return []

print(two_sum([2,7,11,15], 9))
