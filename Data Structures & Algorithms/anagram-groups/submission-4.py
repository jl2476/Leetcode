class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        matchLetters = {}
        for st in strs:
            count = [0] * 26
            for char in st:
                count[ord(char) - ord('a')] += 1 
            
            key = tuple(count)

            if key not in matchLetters:
                default = [] 
                default.append(st)
                matchLetters[key] = matchLetters.get(key, default)
            else:
                matchLetters[key].append(st)
                
        return list(matchLetters.values())
                



            
        