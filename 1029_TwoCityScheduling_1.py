class Solution:
    def twoCitySchedCost(self, costs):
        """
        :param costs: list[list[int]]
        :return: int
        """

        totalCost = 0

        haf =  len(costs)//2

        costs.sort(key=lambda x : x[1] -x[0])

        for i in range(haf):
            totalCost += costs[i][1]

        for i in range(haf, len(costs)):
            totalCost += costs[i][0]

        return totalCost