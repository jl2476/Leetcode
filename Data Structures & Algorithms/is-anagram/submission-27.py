class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 
        countMap = {}
        
        for char in s:
            if char in countMap:
                countMap[char] += 1 
            else:
                countMap[char] = 1
        
        for char in t:
            if char in countMap:
                countMap[char] += 1
            else:
                return False


        for char in countMap:
            if countMap[char] % 2 != 0:
                return False


        return True
            