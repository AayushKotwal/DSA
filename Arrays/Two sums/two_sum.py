class Solution(object):
    def twoSum(self, nums, target):
       hashmap={}
       

       for i in range(len(nums)):
        remainder = target - nums[i]
        if remainder in hashmap :
            return [i,hashmap[remainder]]
        else :
            hashmap[nums[i]]=i 