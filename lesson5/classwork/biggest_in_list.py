nums = [5, 9, 1, 3, 6, 1, 2]
print(nums)

biggest = nums[0]
for i in range(len(nums)):
    if nums [i] > biggest:
        biggest = nums[i]

print(biggest)