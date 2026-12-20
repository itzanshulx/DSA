class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res=[]
        for i in range(len(words)):
            res.append(words[i])
            # print(res)

            if s==''.join(res):
                return True
        return False 