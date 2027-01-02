class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        best=0
        for i in nums:
            if i-1 not in nums:
                length=1
                while i+length in nums:
                    length+=1 # i should keep this even if i+length not in nums, but that would defeat the purpose. maybe i can just keep a base case.
                best=max(best,length) #i realized this is a fix. but still infinite? 
        return best