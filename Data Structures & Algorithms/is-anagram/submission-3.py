class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        letters = {}
        for char in s:
            if char in letters.keys():
                letters[char] += 1
            else:
                letters[char] = 1
        for char in t:
            if char in letters.keys():
                letters[char] += 1
            else:
                return False
        
        for key in letters:
            if letters[key] % 2 != 0:
                return False

        return True