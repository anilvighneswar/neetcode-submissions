class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hset = [0]*26
        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            hset[ord(s[i])-ord('a')] += 1
            hset[ord(t[i])-ord('a')] -= 1
        
        return all(x==0 for x in hset)