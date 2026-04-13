class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sNums = set(nums)

        start = 0 
        longest = 0
        for num in nums:
            # start of a sequence
            if num - 1 not in sNums:
                count = 1
                while (num + count) in sNums:
                    count += 1
            
                longest = max(count, longest)

                
        return longest