class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l, r = 1, max(piles)
        res = r

        while l <= r:

            m = (l + r) // 2
            total_hours = 0

            for pile in piles:

                total_hours += math.ceil(pile / m)

            print()
            if total_hours > h:
                l = m + 1
            else:
                res = min(m, res)
                r = m - 1
            
        return res                





        
        