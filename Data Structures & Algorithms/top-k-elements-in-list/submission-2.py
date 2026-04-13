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
            #bigNum = max(countMap, key=countMap.get) # o(n) worst case


            maxCandidate = 0
            x = 0

            for key, value in countMap.items():

                if value > x:
                    maxCandidate = key
                    x = value
                               
        
            val = countMap.pop(maxCandidate)
            count.append(maxCandidate)

        return count

        