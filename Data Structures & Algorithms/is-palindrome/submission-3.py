class Solution:
    def isPalindrome(self, s: str) -> bool:
        st ="".join(char.lower() for char in s if char.isalnum())
        
        print(st)
        i=0
        j=len(st) -1
        if len(st) == 0:
            return True
        print(j)
        for i in range(0,len(st)):
            if st[i]!=st[j]:
                print(st[i], " : ", st[j] )
                return False
                
            j = j - 1   

            if i >= j:
                return True
            
            
        
        