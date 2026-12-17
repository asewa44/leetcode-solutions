nums = [1, 1, 2]

if not nums:
    k = 0
else:
    k = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[i - 1]:
            nums[k] = nums[i]
            k += 1

print("Бірегей сандар саны:", k)
print("Өзгертілген массив:", nums[:k])
