nums = [1,3,5,6], target = 5
if target in nums:
  for i in range(len(nums)):
    if nums[i]==target:
      print(i)
else:
  for j in  range(len(nums)):
    if target<nums[j]:
      print( j)
    elif nums[-1]<target:
      print(len(nums))
