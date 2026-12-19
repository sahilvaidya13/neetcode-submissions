
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashMap = defaultdict(int)
        for n in nums:
            if hashMap[n] >= 1:
                return True
            hashMap[n] = hashMap.get(n, 0) + 1
        
        return False

        