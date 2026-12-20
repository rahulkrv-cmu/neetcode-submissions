class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""

        encoded = ""
        for s in strs:
            encoded += str(len(s)) + '#' + s

        return encoded


    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        decoded = []
        i = 0
        start = 0
        sz = ''
        while i < len(s):
            if s[i] != '#':
                sz += s[i]
                i += 1
                continue
            decoded.append(
                s[start+len(sz)+1 : start+len(sz)+1+int(sz)]
            )
            start += len(sz) + 1 + int(sz)
            i += 1 + int(sz)
            sz = ''

        return decoded
