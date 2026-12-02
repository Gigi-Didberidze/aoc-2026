with open('input_01.txt', 'r') as f:
    nums = [int(line) for line in f]

counts = sorted([[n, nums.count(n)] for n in set(nums)], key=lambda x: x[1], reverse=True)

print(counts[-1][0] * counts[-2][0] * counts[-3][0])