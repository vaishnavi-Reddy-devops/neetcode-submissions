class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)


obj = Solution()
obj.isAnagram("racecar", "carrace")