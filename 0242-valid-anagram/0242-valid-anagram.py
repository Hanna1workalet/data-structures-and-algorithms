class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        myHashT = {}
        myHashS = {}
        for i in range(len(t)):
            if t[i] in myHashT:
                myHashT[t[i]] += 1
            else: 
                myHashT[t[i]] = 1
            if s[i] in myHashS:
                myHashS[s[i]] += 1
            else: 
                myHashS[s[i]] = 1
        print(myHashS)
        print(myHashT)
        return myHashS == myHashT
        