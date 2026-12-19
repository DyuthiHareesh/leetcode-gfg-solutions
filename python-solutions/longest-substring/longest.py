class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        freq=set()
        max_len=0

        for right in range(len(s)):
            ch = s[right]

            while ch in freq:
                freq.remove(s[left])
                left+=1
            freq.add(ch)

            max_len = max(max_len,right-left+1)

        return max_len
        