from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.hm = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hm[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        # use binary search to find a value in the person's hashmap
        # this value must be less than or equal to the previous value
        values = self.hm.get(key, [])
        #print(values)
        l, r = 0, len(values) - 1
        res = ""

        while l <= r:
            mid = (l + r)//2
            if values[mid][0] <= timestamp:
                l = mid + 1
                res = values[mid][1]
            else:
                r = mid - 1
        
        return res

