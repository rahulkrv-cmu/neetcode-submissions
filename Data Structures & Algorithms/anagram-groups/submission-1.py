class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def isAnagram(first, second):
            if len(first) != len(second):
                return False
            firstd, secondd = {}, {}
            for i in range(len(first)):
                firstd[first[i]] = firstd.get(first[i], 0) + 1
                secondd[second[i]] = secondd.get(second[i], 0) + 1
            return firstd == secondd

        anag = {}
        for s in strs:
            sortd = ''.join(sorted(s))
            anag[sortd] = anag.get(sortd, [])
            anag[sortd].append(s)

        res = []
        for l in anag.values():
            res.append(l)
        
        return res
        

