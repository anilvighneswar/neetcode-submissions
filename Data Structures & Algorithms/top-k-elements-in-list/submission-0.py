class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        bucket = [[] for _ in range(len(nums) + 1)]

        for i in nums:
            counter[i] = 1+counter.get(i,0)

        for n,c in counter.items():
            bucket[c].append(n)

        result = []
        for i in range(len(bucket)-1,0,-1):
            for j in bucket[i]:
                if len(result)==k:
                    return result                    
                result.append(j)
        return result


        