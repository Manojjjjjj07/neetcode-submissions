class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        stack = []
        total_area = 0

        for i in range(n):
            while stack and (height[stack[-1]]<height[i]):
                mid = stack.pop()
                if not stack:
                    break
                h = min(height[stack[-1]], height[i]) - height[mid]
                w = i if not stack else i-stack[-1]-1
                total_area += (h*w)
            stack.append(i)
        
        return total_area
        