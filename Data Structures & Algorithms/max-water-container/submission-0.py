class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r=0, len(heights)-1
        max_area = 0
        while l < r:
            height = min(heights[l], heights[r])
            width = r - l 
            area = width*height
            max_area = max(area, max_area)
            if heights[l] < heights[r]:
                l += 1
                continue
            if heights[l] > heights[r]:
                r -= 1
                continue
            l += 1
        return max_area