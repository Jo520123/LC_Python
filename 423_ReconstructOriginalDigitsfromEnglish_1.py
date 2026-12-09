from collections import Counter


class Solution:
    def originalDigits(self, s):
        """
        :param s:str
        :return:str
        """

        cnt = Counter(s)

        digs = [0] * 10

        digs[0] = cnt['z']
        digs[2] = cnt['w']
        digs[4] = cnt['u']
        digs[6] = cnt['x']
        digs[8] = cnt['g']

        digs[1] = cnt['o'] - digs[0] -digs[2] - digs[4]
        digs[3] = cnt['h'] - digs[8]
        digs[5] = cnt['f'] - digs[4]
        digs[7] = cnt['s'] - digs[6]

        digs[9] = cnt['i'] - digs[5] - digs[6] - digs[8]

        #print(digs)
        return "".join(str(x) * digs[x] for x in range(10))