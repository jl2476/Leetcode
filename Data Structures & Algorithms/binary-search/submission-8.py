class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        if len(nums) == 1:
            return 0 if nums[0] == target else -1
        while left <= right:
            mid = (left + right) // 2
        
            val = nums[mid]
            if val == target: 
                return mid
            elif val > target: # target is on the left side
                right = mid - 1
            else: # target is on the right side
                left = mid + 1
        
        
    
        return -1