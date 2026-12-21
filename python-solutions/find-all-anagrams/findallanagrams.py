class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:

        if len(p) > len(s):
            return []

        p_count = {}
        s_count = {}

        # Step 1: Store character frequencies of p
        for ch in p:
            p_count[ch] = p_count.get(ch, 0) + 1

        # Step 2: Initialize window
        k = len(p)
        left = 0
        right = k - 1
        result = []

        # Step 3: Build the first window (starting from index 0)
        for i in range(k):
            ch = s[i]
            s_count[ch] = s_count.get(ch, 0) + 1

        # Step 4: Check the first window
        if s_count == p_count:
            result.append(left)

        # Step 5: Slide the window
        while right < len(s) - 1:

            # Remove the outgoing character
            s_count[s[left]] -= 1

            if s_count[s[left]] == 0:
                del s_count[s[left]]

            left += 1

            # Add the incoming character
            right += 1
            ch = s[right]
            s_count[ch] = s_count.get(ch, 0) + 1

            # Step 6: Check whether the window is an anagram
            if s_count == p_count:
                result.append(left)

        return result