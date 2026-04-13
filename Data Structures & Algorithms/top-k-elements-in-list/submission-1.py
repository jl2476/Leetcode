class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
                 
        countMap = {}

        for num in nums:

            if num not in countMap:
                countMap[num] = 1
            else:
                countMap[num] += 1

        count = []


   
        for i in range(k):
            bigNum = max(countMap, key=countMap.get)
            val = countMap.pop(bigNum)
            count.append(bigNum)

        return count

        