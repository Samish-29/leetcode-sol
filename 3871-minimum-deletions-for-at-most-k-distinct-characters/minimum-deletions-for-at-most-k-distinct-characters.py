class Solution(object):
    def minDeletion(self, s, k):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        if len(freq) <= k:
            return 0

        counts = sorted(freq.values())

        return sum(counts[:len(freq) - k])