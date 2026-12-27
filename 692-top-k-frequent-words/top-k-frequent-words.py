class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        freq={}
        for word in words:
            freq[word]=freq.get(word,0)+1
        def mysort(x):
            return (-freq[x],x)
        sorted_words=sorted(freq,key=mysort)
        return sorted_words[:k]