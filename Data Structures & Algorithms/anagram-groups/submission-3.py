class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anag = {}
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            idx = tuple(count)
            anag[idx] = anag.get(idx, [])
            anag[idx].append(s)
        
        res = []
        for l in anag.values():
            res.append(l)

        return res

        

