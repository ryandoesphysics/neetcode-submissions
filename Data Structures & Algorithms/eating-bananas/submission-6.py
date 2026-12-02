import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # optimal would be choosing a base rate
        # the base rate means any pile with size < rate automatically means a total += 1
        # we want to eat as slowly as possible i.e. minimise rate

        # it says you can pick whichever pile to start eating from but it shouldn't matter
        def total_hours(rate, array):
            total = 0
            for i in range(len(array)):
                if array[i] <= rate:
                    total += 1
                else:
                    total += math.ceil(array[i]/rate)
                    # if array[i]%rate != 0:
                    #     total += array[i]//rate + 1
                    # else:
                    #     total += array[i]//rate
            return total
        
        #### FINDING THE MINIMUM RATE ####

        # since we have a max, we can limit the right of the binary search to that
        # here left represents lower bound of rate,
        # right represents the upper bound of rate
        
        # we want the rate to converge to a minimum
        # decrease rate (move to the left) if total hours < h (decrease rate so increase total hours closer)
        # increase rate (move to the right) if total hours > h (increase rate)
        # if a rate gives h hours, return the rate
        max_rate = max(piles)
        l, r = 1, max_rate
        min_rate = max_rate
        while l <= r:
            rate = (l+r)//2
            time = total_hours(rate,piles)
            print(l,r)
            print(rate)
            print(time)
            # limiting time to be less than h, and updating the maximum hours/minimum rate (slowest) to eat all bananas

            if time <= h:
                r = rate - 1
                min_rate = min(min_rate, rate)
            else:
                l = rate + 1
        
        return min_rate
        
            
        

        

            
        
            
                