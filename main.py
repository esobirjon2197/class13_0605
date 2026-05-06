
# 25-m
class Transport:
    def __init__(self, capacity):
        self._capacity = capacity
        self._passengers = 0

    def add_passenger(self, n):
        self._passengers += n

    def remove_passenger(self, n):
        self._passengers -= n

    def info(self):
        print(f"Passengers:{self._passengers}")


b1 = Transport(30)

b1.add_passenger(21)
b1.info()

b1.remove_passenger(3)
b1.info()


