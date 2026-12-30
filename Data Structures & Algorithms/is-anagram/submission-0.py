class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       # if len(s)!=len(t):
       #    return False
       # return sorted(s)==sorted(t)
        hashmap1={}
        hashmap2={}
        for ch in s:
            hashmap1[ch]=hashmap1.get(ch,0)+1
        for ch in t:
            hashmap2[ch]=hashmap2.get(ch,0)+1
        print(hashmap1)
        return hashmap1==hashmap2
    
    
