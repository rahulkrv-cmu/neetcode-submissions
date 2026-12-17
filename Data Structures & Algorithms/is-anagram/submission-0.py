class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sarr = [0 for i in range(26)]
        tarr = [0 for i in range(26)]
        for se in s:
            sarr[ord(se) - ord('a')] += 1
        for te in t:
            tarr[ord(te) - ord('a')] += 1
        for i in range(26):
            if sarr[i] != tarr[i]:
                return False
        return True