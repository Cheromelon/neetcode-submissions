class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        #we say it is valid anagram when sorted==sorted
        hashmap={}
        for ch in strs:
            count=[0]*26
            for s in ch:
                count[ord(s)-ord('a')]+=1
            key=tuple(count)
            if key not in hashmap:
                hashmap[key]=[]
            hashmap[key].append(ch)
        values=hashmap.values()
        return list(values)

