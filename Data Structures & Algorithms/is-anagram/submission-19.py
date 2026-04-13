class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t): 
            return False 
        
        countMap = {}

        for i in range(len(s)):
            sCount = countMap.get(s[i]) + 1 if countMap.get(s[i]) else 1
            countMap[s[i]] = sCount


        for i in range(len(t)):
            tCount = countMap.get(t[i]) + 1 if countMap.get(t[i]) else -1

            if tCount == -1:
                return False
            countMap[t[i]] = tCount

        for char in countMap:
            if countMap[char] % 2 != 0:
                return False

        return True


