class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        myDict = {}
        myList = []
        for i in range(0,len(nums)):
            myDict[nums[i]] = i

    
        
        for i in range(0,len(nums)):
            remVal = target - nums[i]
            if remVal in myDict and myDict.get(remVal) != i:
                myList.extend([i,myDict.get(remVal)])
                break

        
        return myList

            
        