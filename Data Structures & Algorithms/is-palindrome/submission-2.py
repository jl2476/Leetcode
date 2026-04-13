class Solution:
    def isPalindrome(self, s: str) -> bool:
        candidate = s.replace(" ","").lower()
        punctuation = ",.?;-'\":"
        for punct in punctuation:
            candidate = candidate.replace(punct, "")

        print(candidate)
        for i in range(len(candidate)):
            print(candidate[i])
            print(candidate[-1 - i])
            if candidate[i] != candidate[-1 - i]:
                return False

        return True

            

