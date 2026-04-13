class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        n = len(nums)
        buckets = [[] for _ in range(n + 1)]

        for num in nums: # defaults to 0 + 1 = 1 if not in the dict
            count[num] = 1 + count.get(num, 0)
        
        for num, count in count.items():
            buckets[count].append(num)

        result = []

        for i in range(n, 0, -1):
            for num in buckets[i]:
                result.append(num)
            if len(result) == k: # when k-solutions are populated
                return result
        



        

