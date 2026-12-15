class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ## sort the array and resultant array
        nums.sort()
        res = []

        ## logic
        for i, a in enumerate(nums):           
            if i > 0 and a == nums[i-1]: 
                continue
            
            ## 2 sum solution
            l, r = i + 1, len(nums) - 1     ## set up pointers

            while l < r: 
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1      ## checking if the l pointer sees the same element when incremented
                    while nums[l] == nums[l-1] and l < r:
                        l += 1

        return res
                
