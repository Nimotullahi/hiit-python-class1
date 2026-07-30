class Car:
    def __init__(self,color,brand,model):
        self.color = color
        self.brand = brand
        self.model = model
        self.is_running = True

    def start(self):
        self.is_running = True 
        print("The car is starting....")

    def stop(self):
        self.is_running = False
        print("The car is stopping.....")

my_car = Car("Balck","Tesla","I no sabi oo")

print(f"Color: {my_car.color}")
print(f"Brand: {my_car.brand}")
print(f"Model: {my_car.model}")
print(f"Is running: {my_car.is_running}")


my_car.start()
print(f"Is running: {my_car.is_running}")

my_car.stop()
print(f"Is running: {my_car.is_running}")

#ingeritance
class Train(Car):
    pass

my_train = Train("Red","Tanko","TT34")
print(f"color: {my_train.color}")
print(f"brand: {my_train.brand}")
print(f"model: {my_train.model}")
