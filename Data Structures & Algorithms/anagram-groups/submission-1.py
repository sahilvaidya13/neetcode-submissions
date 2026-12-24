class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        myDict = defaultdict(list)
        MainList = []
        for word in strs:
            sortedWord = "".join(sorted(word))
            
            myDict[sortedWord].append(word)
        
        for k in myDict.values():
           
            MainList.append(k)

        return MainList



                    
