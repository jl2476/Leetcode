class Solution:

    def encode(self, strs: List[str]) -> str:
        
        res = ""

        if not strs:
            return res 
        
        for st in strs:
            res += st
            res += '©'

        return res

    def decode(self, s: str) -> List[str]:
        strs = []
        if not s:
            return []
        
        currentString = ""
        for char in s:
            if char == '©':
                strs.append(currentString)
                currentString = ""
                continue
            currentString += char
        
        return strs
            
            

    
