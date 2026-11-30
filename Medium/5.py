class Solution:
    def longestPalindrome(self, s: str) -> str:

        longest = ""

        for i in range(len(s)+1):
            
            if s[0:i+1][::-1]== s[0:i+1] and len(s[0:i+1]) > len(longest):
                longest = s[0:i+1]
                continue
            for leftT in range(i+1):
                
                if s[leftT:i+1][::-1]== s[leftT:i+1] and len(s[leftT:i+1]) > len(longest):
                    longest = s[leftT:i+1]
                    break
        return longest
