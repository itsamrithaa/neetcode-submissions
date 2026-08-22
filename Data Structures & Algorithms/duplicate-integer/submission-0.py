class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}
        duplicate_exists = False
        for i, num in enumerate(nums):
            if num in seen:
                duplicate_exists = True
                break
            seen[num] = i
        
        return duplicate_exists