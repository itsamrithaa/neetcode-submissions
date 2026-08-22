class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # init K=i, V=num[i]
        h_map = {}
        for i, n in enumerate(nums): # iterates through num dict
            complement = target - nums[i] # take difference of current num wrto target
            
            # if the difference is stored in map
            # that means we can find the index of that difference 
            # and return i, and that index
            if complement in h_map: 
                return [h_map[complement], i]
            h_map[n] = i
