class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        max_area = 0
        stack = []

        if n == 0:
            return 0
        
        for i in range(n+1):
            while stack and (i==n or heights[stack[-1]]>=heights[i]):
                height = heights[stack.pop()]
                if not stack:
                    width = i
                elif stack:
                    width = i - stack[-1] - 1
                
                max_area = max(max_area, height*width)
            
            stack.append(i)
        
        return max_area

        