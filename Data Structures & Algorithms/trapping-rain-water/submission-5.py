class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left, right = 0, n-1
        left_max, right_max = height[0], height[n-1]
        maxwater = 0

        if n<3:
            return 0

        while left<right:
            if left_max < right_max:
                water = max(left_max, height[left]) - height[left]
                maxwater += water
                left += 1
                if height[left] > left_max:
                    left_max = height[left]
            
            else:
                water = max(right_max, height[right]) - height[right]
                maxwater += water
                right -= 1
                if height[right] > right_max:
                    right_max = height[right]
        
        return maxwater
