class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nset = set(nums)
        l = 1
        maxl = 0
        for n in nset:
            if n-1 not in nset:
                l = 1
                while n+1 in nset:
                    print(n+1)
                    l+=1
                    n=n+1
                maxl = max(maxl,l)
        return maxl
        