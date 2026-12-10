class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        dic = {}
        for i in range(0, len(nums)):
            dic[nums[i]] = i
        
        for i in operations:
            index = dic[i[0]]  
            nums[index] = i[1]
            dic[i[1]] = index
            dic.pop(i[0])
        
        return nums

            


