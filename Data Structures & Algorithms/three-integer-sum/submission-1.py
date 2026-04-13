class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # - nums[i] = nums[j] + nums[k] 
        nums.sort()

        triplets = []

        for i, num in enumerate(nums):
            if num > 0:
                break
            
            # skip duplicate numbers in the loop
            # cut down on the array size
            if i > 0 and num == nums[i - 1]:
                continue
            
            left, right = i + 1, len(nums) - 1

            while left < right:
                threeSum = num + nums[left] + nums[right]

                if threeSum > 0:
                    right -= 1
                elif threeSum < 0:
                    left += 1
                else: # sum = 0 then add solution
                    triplets.append([num, nums[left], nums[right]])
                    
                    # close the range and check for more triplets
                    left += 1
                    right -= 1

                    # account for duplicates on the lefthand side
                    while nums[left] == nums[left - 1] and left < right:
                        left +=1

        return triplets