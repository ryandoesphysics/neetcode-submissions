from operator import itemgetter
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # target is the maximum distance
        # find the amount of time taken to get there
        # in general, t = (target - pos)/speed
        # if a car takes <= time than the front car to arrive, joins fleet
        # if car takes more time than the front car to arrive,separates fleet
        # if we use this logic, the car fleets will reach a sandwiching state
        # better to reverse the position of the cars
        # so invert our logic from before
        # if a car takes more or equal time than the rear car -> join
        # if a car takes less than the rear car -> separate this becomes lead
        ## algorithm
        # stack of [t, pos_vel]
        # whenever a car joins the previous fleet, pop that shi
        # whenever a car doesnt join the previous fleet, leave that shi
        # len of stack will be the number of fleets
        if len(position) == 1:
            return 1
        def time(pos_vel: tuple)->float:
            return float((target - pos_vel[0])/pos_vel[1])
        pos_vel = zip(position, speed)
        pos_vel = sorted(pos_vel, key = itemgetter(0), reverse = True)
        stack = [time(pos_vel[0])]
        # we should end up with stack of times that are monotonic increasing
        for i in range(1,len(pos_vel)):
            # while stack not empty and this car joins fleet
            # so this car's time < car in front
            # yo keep the slowest cars in the stack
            stack.append(time(pos_vel[i]))
            # if car behind reaches target faster than the car in front
            # they become one fleet
            if stack[-1] <= stack[-2]:
                stack.pop()
            # if not then they become 2 fleets
            
        return len(stack)
# i want the car fleet to return the size of the stack = number of fleets
# so then number of fleets = number of fleet heads
# if one car joins the one in front, they form one fleet,
# -> do not append.
# if it doesnt join the car in front, there are two fleets
# -> append
# are there any cases where i need to pop the first one?
# not really
# OR, load of all them into a stack
# go through them, if 

