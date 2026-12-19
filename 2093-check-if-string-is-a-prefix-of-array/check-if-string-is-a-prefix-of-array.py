class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        res=""
        for i in range(len(words)):
            res+=words[i]
            print(res)

            if s==res:
                return True
        return False 