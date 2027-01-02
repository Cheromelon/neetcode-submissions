class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string=""
        for i in range(len(strs)):
            n=len(strs[i])
            encoded_string+=str(n)+'#'+strs[i]
        return encoded_string
    def decode(self, s: str) -> List[str]:
        #now we need to write logic for decoding
        decoded=[]
        i = 0
        while i < len(s):
            j = s.find('#', i)
            length = int(s[i:j])
            decoded.append(s[j+1 : j+1+length])
            i = j + 1 + length
        return decoded