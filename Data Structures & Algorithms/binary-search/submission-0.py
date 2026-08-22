class Solution:
    def search(self, nums: List[int], target: int) -> int:

        ''' 
        notes:
        - use l and r array
        - mid = l + (r - l) / 2 or (l + r) / 2
        if mid < target that means the target value is in the right half so update left pointer, vice versa
        return -1 if target not found
        iterate until left pointer is less than or equal to r
        for example:
            nums = [3]
            l = 0 r = 0 returns 3 or -1

        '''
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if nums[m] > target:
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                return m
        return -1
        
