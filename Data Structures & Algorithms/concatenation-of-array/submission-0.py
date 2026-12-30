class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n=len(nums)
        ans=[0]*2*n
        i=0
        while i<len(ans):
            if i>=len(nums):
                k=i%len(nums)
                ans[i]=nums[k]
            else:
                ans[i]=nums[i]
            i+=1
        return ans