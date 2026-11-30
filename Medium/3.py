class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        Chars = set()
        left, MaxLength = 0, 0
        for right in range(len(s)):
            while s[right] in Chars:
                Chars.remove(s[left])
                left+=1
            Chars.add(s[right])
            MaxLength = max(MaxLength, right - left +1)
        
        return MaxLength