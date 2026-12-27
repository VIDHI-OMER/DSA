class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 30:
            return "Orange"
        elif timer == 0:
            return "Green"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"
        