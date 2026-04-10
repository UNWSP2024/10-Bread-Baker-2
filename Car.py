# Name: Ariana Fafach
# Date: 4/10/2026
# Title: Program # 2: Car Class


# Program # 2: Car Class
# Write a class named Car that has the following data attributes:

# __year_model (for the car's year model)
# __make (for the make of the car)
# __speed (for the car's current speed)
# The Car class should have an __init__ method that accepts the car's year model and make as arguments.  These values should be assigned to the object's __year_model and __make data attributes.  It should also assign 0 to the __speed data attribute.

# The class should also have the following methods:

# The accelerate method should add 5 to the speed data attribute each time it it called.
# The brake method should subtract 5 from the speed data attribute each time it is called.
# The get_speed method should return the current speed.
# Next, design a program that creates a Car object then calls the accelerate method five times.  After each call to the accelerate method, get the current speed of the car and display it.  The call the brake method.  After each call to the brake method, get the current speed of the car and display it.


# Make Car class:
class Car:
    def __init__(self, year_model, make):
        self.__year_model = year_model
        self.__make = make
        self.__speed = 0
    
    # Accelerate method adds 5 to the speed each time it is run:
    def accelerate(self):
        self.__speed += 5

    # Brake method subtracts 5 from the speed each time it is run:
    def brake(self):
        self.__speed -= 5

    # Get_speed method returns the speed:
    def get_speed(self):
        return self.__speed

# Define main function:
def main():
    # Pass in the car's year and make:
    my_car = Car(2000, "Toyota")

    # Call the accelerate method five times and display the speed each time:
    for i in range(1,6):
        my_car.accelerate()
        print(f"After accelerating {i} times, the speed of the car is {my_car.get_speed()}")

    # Call the brake method five times and display the speed each time:
    for i in range(1,6):
        my_car.brake()
        print(f"After braking {i} times, the speed of the car is {my_car.get_speed()}")

# Call main function:
if __name__ == '__main__':
    main()