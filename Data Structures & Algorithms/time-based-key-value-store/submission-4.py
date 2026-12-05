from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.hm = defaultdict(dict)

    def set(self, key: str, value: str, timestamp: int) -> None:
        person = self.hm[key] 
        person[timestamp] = value
        self.hm[key] = person
        return

    def get(self, key: str, timestamp: int) -> str:
        person = self.hm[key]
        if not person:
            return ""
        # use binary search to find a value in the person's hashmap
        # this value must be less than or equal to the previous value
        person_time = list(person.keys())
        l, r = 0, len(person_time) - 1
        timestamp_prev = 0
        while l <= r:
            mid = (l + r)//2
            if person_time[mid] == timestamp:
                return person[timestamp]
            if person_time[mid] < timestamp:
                l = mid + 1
                timestamp_prev = max(person_time[mid], timestamp_prev)
            else:
                r = mid - 1
        
        try:
            return person[timestamp_prev]
        except KeyError:
            return ""


            # i want the recent most entry compared to the get request
            # so 
        
