class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #main goal is to find x+y=target, we need to find x,y
        #the usual x+y=target is a 2 nested loop with o(n^2)
        #now suppose if we do y=target-x 
        hashmap={}
        for i in range(len(nums)):
            diff=target-nums[i]
            #here nums[i] is variable so we store it in hashmap
            if diff in hashmap:
                return [hashmap[diff],i]
            hashmap[nums[i]]=i