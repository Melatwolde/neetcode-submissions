class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s = Counter(s)
        count_t = Counter(t)
        for i in range(len(s)):
            if count_s == count_t:
                return True
            
            
        # print(count_s.get(key))
        return False