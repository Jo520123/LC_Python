class Solution:
    def reverseStr(self, s, k):
        """
        :param s: str
        :param k: int
        :return: str
        """
        n = len(s)
        list_s = list(s)

        for i in range(0, n, 2*k):
            l = i
            r = min(n-1, i+k-1)

            while l < r:
                list_s[l], list_s[r] = list_s[r], list_s[l]

                l += 1
                r -= 1

        return "".join(list_s)