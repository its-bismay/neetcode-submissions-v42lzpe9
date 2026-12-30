class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l = 0
        r = len(nums) - 1
        ans =[]

        while l <= r:
            lsq = nums[l] ** 2
            rsq = nums[r] ** 2

            if lsq >= rsq:
                ans.append(lsq)
                l += 1
            else:
                ans.append(rsq)
                r -= 1
        
        return ans[::-1]
        