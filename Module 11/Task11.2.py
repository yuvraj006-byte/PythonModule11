import random

class Car:
    def __init__(self, registration_number, maximum_speed):
        self.current_speed = 0
        self.maximum_speed = maximum_speed
        self.travelled_distance = 0
        self.registration_number = registration_number

    def accelerate(self, change_in_speed):
        self.current_speed += change_in_speed
        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif self.current_speed < 0:
            self.current_speed = 0    

    def drive(self, time):
        self.travelled_distance += self.current_speed * time


class ElectricCar(Car):
    def __init__(self, registration_number, maximum_speed, capacity):
        super().__init__(registration_number, maximum_speed)
        self.capacity = capacity

class GasolineCar(Car):
    def __init__(self, registration_number, maximum_speed, capacity):
        super().__init__(registration_number, maximum_speed)
        self.capacity = capacity

electric = ElectricCar("ABC-15", 180, 52.5)
gasoline = GasolineCar("ABC-123", 165, 32.3)

speed_elc =  random.randint(100, electric.maximum_speed)
speed_gas =  random.randint(100, gasoline.maximum_speed)

electric.accelerate(speed_elc)
electric.drive(3)

gasoline.accelerate(speed_gas)
gasoline.drive(3)

print("======Electric Car======")

print(f"\nPlate No:{electric.registration_number}\nDistance Travelled: {electric.travelled_distance}\nSpeed: {electric.current_speed}\nCapacity: {electric.capacity}")

print("\n======Gasoline Car======")

print(f"\nPlate No:{gasoline.registration_number}\nDistance Travelled: {gasoline.travelled_distance}\nSpeed: {gasoline.current_speed}\nCapacity: {gasoline.capacity}")