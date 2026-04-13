class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t): 
            return False 
        
        sMap = {}
        tMap = {}

        for i in range(len(s)):
            sCount = sMap.get(s[i]) + 1 if sMap.get(s[i]) else 1
            tCount = tMap.get(t[i]) + 1 if tMap.get(t[i]) else 1
            sMap[s[i]] = sCount
            tMap[t[i]] = tCount
        
        for char in s:
            if not tMap.get(char): # if the value doesn't exist in the in the t string then not an anagram
                return False
            if sMap.get(char) != tMap.get(char):
                return False

        return True


