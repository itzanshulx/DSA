class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s=set(nums)
        longest=0
        x,count=0,0
        for num in s:
            if num-1 not in s:
                count=1
                x=num
            while x+1 in s:
                count+=1
                x+=1
            longest=max(longest,count)
        return longest