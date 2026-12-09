class Solution:
    def characterReplacement(self, s, k):
        """
        :param s:str
        :param k:int
        :return:int
        """


        maxFre = 0
        charList = [0] * 26
        maxLen = 0
        l = 0


        for r in range(len(s)):
            idx = ord(s[r]) - ord("A")
            charList[idx] += 1

            if charList[idx] > maxFre:
                maxFre = charList[idx]

            while (r - l + 1) - maxFre > k:
                charList[ord(s[l]) - ord("A")] -= 1
                l += 1

            windowLen = r - l + 1


            if windowLen > maxLen:
                maxLen = windowLen


        return maxLen
