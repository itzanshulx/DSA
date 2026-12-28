class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        pref_sum,curr_sum=0,0
        freq = {0:1}
        count=0
        for i in range(len(nums)):
            pref_sum+=nums[i]
            ans=pref_sum-k
            if ans in freq:
                count+=freq[ans]
            freq[pref_sum]=freq.get(pref_sum ,0)+1
        return count
