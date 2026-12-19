class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        new1 = "".join(sorted(s))
        new2 = "".join(sorted(t))
        print("s",new1)
        print("t",new2)

        if(new1==new2):
            return True
        else:
            return False
        