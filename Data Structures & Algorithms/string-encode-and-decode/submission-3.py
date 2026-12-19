class Solution:

    def encode(self, strs: List[str]) -> str:
        delimeter = "__"
        if len(strs)==0:
            return "BLANK"
        elif len(strs)==1:
            return strs[0]
        else:
            encoded = delimeter.join(strs)
            return encoded
        

        

    def decode(self, s: str) -> List[str]:

        if s == "BLANK":
            return []
        
        decoded = s.split("__")
        return decoded
        
