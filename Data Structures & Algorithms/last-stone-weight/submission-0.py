class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        

        while len(stones) > 1:
            stones.sort()

            if len(stones) >= 2:
                x = stones[len(stones) - 1]
                y = stones[len(stones) - 2]

            if x == y:
                stones.remove(x)
                stones.remove(y)
            elif(x > y):
                stones[len(stones) - 1] = x - y
                stones.remove(y)

        if len(stones) == 1:
            return stones[0]

        return 0


            
    