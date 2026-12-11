class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ## set up pointers
        index1 = 0
        index2 = len(numbers) - 1

        ## logic
        while index1 < index2: 
            if numbers[index1] + numbers[index2] == target: 
                return [index1 + 1, index2 + 1]

            if numbers[index1] + numbers[index2] < target: 
                index1 += 1
            
            if numbers[index1] + numbers[index2] > target: 
                index2 -= 1