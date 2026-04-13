class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        targets = {}
        for i in range(len(nums)): # start from the end of list
            complement = target - nums[i]

            if complement in targets.keys():
                return [targets[complement], i]
            
            targets[nums[i]] = i
        return []