class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap={}
        n=len(nums)
        for num in nums:
            hashmap[num]=hashmap.get(num,0)+1
        for num in hashmap:
            if hashmap[num]>n/2:
                return num