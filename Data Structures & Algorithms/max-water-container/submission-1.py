class Solution:
    def maxArea(self, heights: List[int]) -> int:
        most = 0
        left = 0
        right = len(heights) - 1

        while left < right:
            width = abs(left - right)
            most = max(most, min(heights[left], heights[right]) * width)
            if heights[left] <= heights[right]:
                left += 1
            elif heights[left] >= heights[right]:
                right -= 1
        return most