class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        myHash = {}
        for i in range(len(t)):
            if t[i] in myHash:
                myHash[t[i]] += 1
                if myHash[t[i]] == 0:
                    del myHash[t[i]]
            else: 
                myHash[t[i]] = 1
            if s[i] in myHash:
                myHash[s[i]] -= 1
                if myHash[s[i]] == 0:
                    del myHash[s[i]]
            else: 
                myHash[s[i]] = -1
        return not myHash 
        
        