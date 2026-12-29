class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        best = 0
        while l < r:
            if height[l] < height[r]:
                res = height[l] * (r-l)
                l+=1
            else:
                res = height[r] * (r-l)
                r-=1
            if res > best:
                best = res
        return best

