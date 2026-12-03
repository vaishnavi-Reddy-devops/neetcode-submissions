class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        CounterS, CounterT = {}, {}

        for i in s:
            CounterS[i] = CounterS.get(i, 0) + 1

        for i in t:
            CounterT[i] = CounterT.get(i, 0) + 1

        for ch in CounterS:
            if CounterS[ch] != CounterT.get(ch,0):
                return False

        return True


obj = Solution()
obj.isAnagram("racecar", "carrace")
