class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter = {}
        
        if len(s) != len(t):
            return False
        for i in s:
            counter[i] = counter.get(i,0)+1
        for i in t:
            counter[i] = counter.get(i,0)-1

        for value in counter.values():
            if value != 0:
                return False
        return True


obj = Solution()
obj.isAnagram("racecar", "carrace")