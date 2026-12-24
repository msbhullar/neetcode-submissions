class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        if sum(cost)>sum(gas):
            return -1
        unused_gas = [gas[i]-cost[i] for i in range(len(gas))]
        #print(unused_gas)

        maxi = -1
        max_num = -float('inf')
        for i in range(len(gas)-1, -1,-1):
            if i != len(gas)-1:
                unused_gas[i] += unused_gas[i+1]

            if unused_gas[i] >= 0 and unused_gas[i]>max_num:
                max_num = unused_gas[i]
                maxi = i

        #print(unused_gas)

        return maxi
        