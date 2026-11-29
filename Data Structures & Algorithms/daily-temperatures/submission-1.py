class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # stack right WE STACK TS
        # save final temp
        res = [0]*len(temperatures)
        if len(set(temperatures)) == 1:
            return res
        stack = []
        
        for i, t in enumerate(temperatures):
            # at this point in the list of temperatures including index
            # if there is something in the stack already, 
            # compare temp today with the end of the stack
            # while temp today > temp end of stack
            #      we pop end of stack (giving us the temp end stack & index)
            #      using the index, 
            #      res[index] = the index diff between (today and the 
            #                           day index of the end of stack)
            #      compare the end of stack again (since popped)
            #      if we didnt pop, the while loop condition is unfulfilled
            # we append the [temperature, day index] pair to the stack

            while stack and t > stack[-1][0]:
                stackT, stackInd = stack.pop()
                res[stackInd] = (i - stackInd)
            stack.append([t,i])
        return res
                    
                    




# if next larger, pop end of stack, compare next in stack, continue, 
# stop when there exists a number larger than the end of the stack
# pop the end of the stack until we reach a number in the stack greater than or equal to our current number
# we count the number of pops until we get there then put that into res array