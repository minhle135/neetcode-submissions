class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False

        Dems,Demt = {},{}
        for i in range(len(s)):
            Dems[s[i]] = Dems.get(s[i],0)+1
            Demt[t[i]] = Demt.get(t[i],0)+1

        if(Demt == Dems): 
            return True
        else:
            return False