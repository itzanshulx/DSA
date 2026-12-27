class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1

        bucket=[[] for i in range(len(s)+1)]

        for ch,count in freq.items():
            bucket[count].append(ch)

        result=""
        for i in range(len(bucket)-1,0,-1):
            for ch in bucket[i]:
                result+=ch*i
        return result