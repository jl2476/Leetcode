class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        matchLetters = {}
        for st in strs:
            count = [0] * 26
            for char in st:
                count[ord(char) - ord('a')] += 1 
            
            if tuple(count) not in matchLetters:
                matchLetters[tuple(count)] = []
                matchLetters[tuple(count)].append(st)
            else:
                matchLetters[tuple(count)].append(st)
                
            print(tuple(count))

        return list(matchLetters.values())
                



            
        