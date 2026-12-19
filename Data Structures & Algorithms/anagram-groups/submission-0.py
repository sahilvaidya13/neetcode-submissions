class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            key = tuple(sorted(word))
            groups[key].append(word)
        # print(groups.values())
        ans = []
        for value in groups.values():
            ans.append(value)
        return ans



                    
