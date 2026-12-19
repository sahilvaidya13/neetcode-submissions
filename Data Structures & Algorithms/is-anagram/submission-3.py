class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        my_map = defaultdict(str)

        for char in s:
            my_map[char] = my_map.get(char,0) + 1
        

        for char in t:
            my_map[char] = my_map.get(char,0) - 1

        
        all_zeros = all(v == 0 for v in my_map.values())

        return all_zeros

        
        