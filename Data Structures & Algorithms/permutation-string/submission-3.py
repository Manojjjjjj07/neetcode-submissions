class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_bucket = [0]*26
        for ch in s1:
            s1_bucket[ord(ch)-ord("a")] += 1
        
        s2_bucket = [0]*26
        left = 0
        for right in range(len(s2)):
            
            while (right-left)>=len(s1):
                index = s2[left]
                s2_bucket[ord(index)-ord("a")] -= 1
                left += 1
            
            s2_bucket[ord(s2[right])-ord("a")] += 1

            if s2_bucket == s1_bucket:
                return True
                
        return False

        