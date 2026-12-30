class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dict={}
        for ch in arr:
            dict[ch]=dict.get(ch,0)+1
        
        for ch in arr:
            if dict[ch]==1:
                k-=1
            if k==0:
                return ch
        return ""