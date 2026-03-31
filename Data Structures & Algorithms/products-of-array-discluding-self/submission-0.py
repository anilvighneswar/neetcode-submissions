class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prev = [1] * n
        nex = [1] * n

        for i in range(1, n):
            prev[i] = prev[i - 1] * nums[i - 1]
            nex[n - 1 - i] = nex[n - i] * nums[n - i]
        res = []
        for i in range(n):
            res.append(prev[i]*nex[i])
        return res
