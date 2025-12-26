numbers = input().split()

nums = []
for n in numbers:
    nums.append(int(n))

sum_odd = 0
for x in nums:
    if x % 2 != 0:
        sum_odd = sum_odd + x

print(sum_odd)
