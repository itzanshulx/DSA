class Solution(object):
    def topKFrequent(self, words, k):
        """
        :type words: List[str]
        :type k: int
        :rtype: List[str]
        """
        freq={}
        for word in words:
            freq[word]=freq.get(word,0)+1

        def mysort(x):
            return (-freq[x],x)
        sorted_word=sorted(freq,key=mysort)
        return sorted_word[:k]