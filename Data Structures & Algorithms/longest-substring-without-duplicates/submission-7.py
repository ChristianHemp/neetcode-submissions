class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        result = 0

        left = 0
        for right in range(len(s)):
            if s[right] not in window:
                window.add(s[right])
                result = max(result, right - left + 1)
            else:
                while s[left] != s[right]:
                    window.remove(s[left])
                    left += 1
                left += 1
        
        return result