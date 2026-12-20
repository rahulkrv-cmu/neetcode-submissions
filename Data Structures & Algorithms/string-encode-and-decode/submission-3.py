class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""

        sizes = []
        for s in strs:
            sizes.append( str(len(s)) )
        
        encoded = ','.join(sizes) + '#'
        for s in strs:
            encoded += s
        
        print(encoded)
        return encoded


    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        sizes = []
        i = 0
        sz = ''
        while s[i] != '#':
            if s[i] == ',':
                sizes.append(int(sz))
                sz = ''
                i += 1
                continue
            sz += s[i]
            i += 1
        sizes.append(int(sz))
        i += 1

        decoded = []
        for sz in sizes:
            decoded.append(s[i:i+sz])
            i += sz
        
        return decoded
