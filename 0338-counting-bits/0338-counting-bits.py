class Solution:
    def countBits(self, n: int) -> list[int]:
        ans = []
        for i in range(n+1):
            count = 0
            num = i
            while num:
                if num & 1:
                    count += 1
                num = num >> 1
            ans.append(count)
        return ans