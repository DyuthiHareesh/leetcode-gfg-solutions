class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        min_len = min(len(word) for word in strs)

        for i in range(min_len):

            char = strs[0][i]

            for j in range(1, len(strs)):
                if strs[j][i] != char:
                    return strs[0][:i]

        return strs[0][:min_len]
        