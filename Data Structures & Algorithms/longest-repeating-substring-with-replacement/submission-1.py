from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        freq = defaultdict(int)
        left = 0
        maxlength = 0
        maxfreq = 0

        for right in range(n):
            freq[s[right]] += 1
            if freq[s[right]]>maxfreq:
                maxfreq = freq[s[right]]
            
            while (right-left+1)-maxfreq > k:
                freq[s[left]] -= 1
                left += 1
            
            maxlength = max(maxlength, right-left+1)
        
        return maxlength

        

        