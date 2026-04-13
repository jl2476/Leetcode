class Solution:
    def isPalindrome(self, s: str) -> bool:
        candidate = s.replace(" ","").lower()
        punctuation = ",.?;-'\":"
        for punct in punctuation:
            candidate = candidate.replace(punct, "")

        for i in range(len(candidate)):
            if candidate[i] != candidate[-1 - i]:
                return False

        return True

            

