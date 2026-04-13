class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        if not nums:
            return []

        res = [0] * len(nums)

        res[0] = 1

        # builds up prefix product (to the left of index i)
        for i in range(1, len(nums)):
            res[i] = nums[i - 1] * res[i - 1]

        # nums = 1 2 4 6
        # res = 1 1 2 8

        prod = 1 

        # builds up suffix product (to the right of index i)
        for i in range(len(nums) -1, -1, -1):
            res[i] = res[i] * prod
            prod *= nums[i]
        
        # suffix products * prefix products for that index = 
        # product of all elements other than index
    
        return res
            
