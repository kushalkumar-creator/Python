class Car:
    total_car = 0

    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model
        Car.total_car += 1

    def get_brand(self):
        return self.__brand + " !"

    def full_name(self):
        return f"{self.__brand} {self.__model}"

    def fuel_type(self):
        return "Petrol or Diesel"

    @staticmethod
    def general_description():
        return "Cars are the means of transport"

    @property
    def model(self):
        return self.__model


class ElectricCar(Car):
    def __init__(self, brand, model, battersize):
        super().__init__(brand, model)
        self.battersize = battersize

    def fuel_type(self):
        return "Electric Charge"


# my_tesla = ElectricCar("Tesla", "Model S", "85kwh")

# print(isinstance(my_tesla, Car))
# print(isinstance(my_tesla, ElectricCar))


# my_car.model = "City"

# my_car = Car("Tata", "Safari")
# Car("Tata", "Nexon")

# print(my_car.model)

# Car("Tata", "Nexon")

# print(my_car.general_description())
# print(Car.general_description())

# print(my_tesla.full_name())

# print(my_tesla.fuel_type())
# print(safari.fuel_type())

# print(Car.total_car)


class Battery:
    def battery_info(self):
        return "This is Battery"


class Engine:
    def engine_info(self):
        return "This is Engine"


class ElectricCar2(Battery, Engine, Car):
    pass


my_new_tesla = ElectricCar2("Tesla", "Model S")

print(my_new_tesla.engine_info())
print(my_new_tesla.battery_info())
