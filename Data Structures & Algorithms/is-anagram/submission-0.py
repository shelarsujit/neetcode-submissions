class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        count = [0]*26
        for count_s, count_t in zip(s,t):
            count[ord(count_s)-ord("a")]+=1
            count[ord(count_t)-ord("a")]-=1
        return all(value ==0 for value in count)