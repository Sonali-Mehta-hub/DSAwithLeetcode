class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        left = 0
        right = n-1
        maxArea = float("-inf")
        area = 0

        while left <= right:
            if height[left] < height[right]:
                area = height[left] * (right - left)
                maxArea = max(maxArea,area)
                left += 1

            else:
                area = height[right] * (right - left)
                maxArea = max(maxArea,area)
                right -= 1

        return maxArea

     