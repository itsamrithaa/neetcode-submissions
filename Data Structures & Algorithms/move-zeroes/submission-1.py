class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if not nums: 
            return []

        write = 1
        for read in range(len(nums)):
            if nums[read] != 0:
                temp = nums[write - 1]
                nums[write - 1] = nums[read]
                nums[read] = temp
                write += 1
        return nums