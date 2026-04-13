class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 

        letters = {}

        for char in s:
            count = letters.get(char) + 1 if char in letters else 1
            letters[char] = count

        for char in t:
            count = letters.get(char) + 1 if char in letters else -1

            if count == -1:
                return False
    
            letters[char] = count
    
        for char in letters:
            if letters.get(char) % 2 != 0:
                return False


        return True