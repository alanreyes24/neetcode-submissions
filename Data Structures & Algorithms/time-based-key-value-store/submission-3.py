class TimeMap:

    def __init__(self):

        self.track = {}
        

        # check if this is the right idea later
        

    def set(self, key: str, value: str, timestamp: int) -> None:

        if key not in self.track:
            self.track[key] = [(timestamp, value)]
        else:
            self.track[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:

        values = self.track.get(key)

        if not values:
            return ""

        l, r = 0, len(values) - 1
        answer = ''

        while l <= r:

            m = (l + r) // 2

            if values[m][0] == timestamp:
                return values[m][1]
            elif values[m][0] > timestamp:
                r = m - 1
            else:
                answer = values[m][1]
                l = m + 1
        
        return answer





    

        
        
