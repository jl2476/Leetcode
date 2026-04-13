class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1
        while i < len(numbers):
            while j >= 0:
                val = target - numbers[i] - numbers[j]
                if val == 0:
                    return [i + 1, j + 1]
                elif val < 0:
                    j -= 1
                else:
                    i += 1
        return []
    
        
                