class Solution:
    def bulbSwitch(self, n: int) -> int:
        #perfect square has on Frequency more as it has odd number of pairs
        #we will find perfect square till n
        # till n perfect square is nearly sqrt of n
        return math.floor(n**0.5)

        