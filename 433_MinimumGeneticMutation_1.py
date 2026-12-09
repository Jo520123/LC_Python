from collections import deque

class Solution:
    def minMutation(self, startGene, endGene, bank):
        """
        :param startGene: str
        :param endGene: str
        :param bank: list[str]
        :return: int
        """

        bank_set = set(bank)
        visited = {startGene}

        genes = ('A', 'C', 'G', 'T')

        if startGene == endGene:
            return 0

        if endGene not in bank_set:
            return -1

        q = deque([(startGene,0)])


        while q:

            curr, step = q.popleft()

            if curr == endGene:
                return step

            for i in range(len(curr)):

                for c in genes:

                    if c == curr[i]:
                        continue

                    mutate = curr[:i] + c + curr[i+1:]

                    if mutate in bank_set and mutate not in visited:
                        visited.add(mutate)
                        q.append((mutate,step+1))


        return -1