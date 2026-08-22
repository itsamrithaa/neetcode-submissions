# brute force approach
# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         for i in range(len(nums)):
#             for j in range(len(nums)):
#                 if nums[i] + nums[j] == target:
#                     return [i,j]
        
#         return []

# # sorted approach
# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         # create an array and copy everything from nums
#         A = []
#         for i, num in ennumerate(nums):
#             A.append[num, i]
        
#         A.sort()

#         i, j = 0, len(nums) - 1
#         while i < j:
#             cur = A[i][0] + A[j][0]

# hash map


# sorted approach
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h_map = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in h_map:
                return [h_map[complement], i]
                break
            else:
                h_map[num] = i
