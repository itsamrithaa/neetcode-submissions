class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def lower_bound(nums, target):
            left, right = 0, len(nums)
            while left < right:
                mid = (right + left) // 2
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid
            return left
        
        def upper_bound(nums, target):
            left, right = 0, len(nums)
            while left < right:
                mid = (right + left) // 2
                if nums[mid] <= target:
                    left = mid +1
                else:
                    right = mid
            return left
        
        first = lower_bound(nums, target)
        if first == len(nums) or nums[first] != target:
            return [-1, -1]
        last = upper_bound(nums, target) - 1
        return [first, last]