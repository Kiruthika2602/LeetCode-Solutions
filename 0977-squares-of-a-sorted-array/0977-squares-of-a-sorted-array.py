class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [0]*n
        l, r = 0, n -1
        for pos in range(n-1,-1,-1):
            l_sq = nums[l]*nums[l]
            r_sq = nums[r]*nums[r]
            if l_sq>r_sq:
                res[pos] = l_sq
                l+=1
            else:
                res[pos] = r_sq
                r-=1
        return res
        