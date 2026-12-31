from collections import Counter, defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s)<len(t):
            return ""

        minlen = float("inf")
        required = dict(Counter(t))
        start = 0
        count = 0
        j = 0
        current = defaultdict(int)
        for i in range(len(s)):
            char = s[i]
            current[char] += 1
            if char in required and current[char] == required[char]:
                count += 1
            
            while count == len(required):
                length = i-j+1
                if minlen > length:
                    minlen = length
                    start = j
                left_char = s[j]
                current[left_char] -= 1
                if left_char in required and current[left_char]<required[left_char]:
                    count -= 1
                j += 1
        
        return "" if minlen==float("inf") else s[start:start+minlen]
