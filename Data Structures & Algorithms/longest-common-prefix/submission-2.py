class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return strs[0]

        same = ""
        i = 0
        while i < len(strs[0]) and i < len(strs[1]):
            if strs[0][i] == strs[1][i] :
                same += strs[0][i]
                i += 1
            else :
                break
        for word in strs[2:]:
            same = same[:len(word)]
            
            for j in range(len(same)):
                if same[j] != word[j]:
                    same = same[:j]  # Keep everything BEFORE the mismatch
                    break            # Stop checking this word once a mismatch is found
            
            if same == "":
                return ""

        return same


        