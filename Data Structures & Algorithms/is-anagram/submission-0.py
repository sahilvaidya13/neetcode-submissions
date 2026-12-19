class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        A = {}
        for i in range(len(s)):
            A[s[i]] = A.get(s[i], 0) + 1
            
        print(A)
        for i in range(len(t)):
            
            A[t[i]] = A.get(t[i], 0) - 1
        print(A)
        all_zero = all(v == 0 for v in A.values())
        
        return all_zero

        