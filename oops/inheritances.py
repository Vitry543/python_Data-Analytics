# Inheritance
# Single Inheritance


'''class RBI(): #Parent class
    cash = 100000
    def available_cash(cls):
        print("The available cash is",cls.cash)
        print("The available cash is",RBI.cash)
class SBI(RBI):
    cash = 50000
    def new_cash(cls):
        print("New cash is",cls.cash+cls.cash)
        print("New Cash is",cls.cash+RBI.cash)
a=SBI()
a.available_cash()
a.new_cash()
'''

# Multiple Inheritance

'''class Father():
    height = 55
    def heights(self):
        print("Height",self.height)
class Mother():
    weight = 65
    def weights(self):
        print("Weight",self.weight)
class Kid(Father,Mother):
    DoB = "05-03-2004"
    def dob(self):
        print("DOB is ",self.DoB)
a=Kid()
a.dob()
a.weights()
a.heights()
'''

'''class Father():
    height = 55
    def heights(self):
        pass
class Mother():
    weight = 65
    def weights(self):
        pass
class Kid(Father,Mother):
    DoB = "05-03-2004"
    def dob(self):
        print("DOB is ",self.DoB)
        print("Height",self.height)
        print("Weight",self.weight)
a=Kid()
a.dob()
a.weights()
a.heights()'''

'''class Father():
    height = 55
    def heights(self):
        print("Weight",self.height)
class Mother():
    weight = 65
    def weights(self):
        print("Weight",self.weight)
class Kid(Father,Mother):
    DoB = "05-03-2004"
    def dob(self):
        print("DOB is ",self.DoB)
        self.heights()
        self.weights()
a=Kid()
a.dob()'''


# Multi-Level Inheritance
'''class grandparent():
    def land(self):
        print("Inherted Land")
class parent(grandparent):
    def house(self):
        print("Inherted House")
class child(parent):
    def bike(self):
        print("Inherted Bike")
a=child()
a.land()
a.house()
a.bike()'''


'''class grandparent():
    def land(self):
        print("Inherted Land")
class parent(grandparent):
    def house(self):
        print("Inherted House")
class child(parent):
    def bike(self):
        print("Inherted Bike")
        self.house()
        self.land()
a=child()
a.bike()'''

'''# Base class (Grandparent)
class Vehicle:
    def start_engine(self):
        print("Engine started.")

# Intermediate class (Parent) - inherits from Vehicle
class Car(Vehicle):
    def drive(self):
        print("Car is driving.")

# Derived class (Child) - inherits from Car
class ElectricCar(Car):
    def charge(self):
        print("Battery is charging.")

# Creating an instance of the lowest class
my_ev = ElectricCar()
my_ev.start_engine()  # Inherited from Vehicle
my_ev.drive()         # Inherited from Car
my_ev.charge()        # Defined in ElectricCar
'''

# Hierarchical Inheritance

'''class codegnan():
    def company(self):
        print("Both Working in codegnan")
class trainer(codegnan):
    def company(self):
        print("Trainer in Codegnan")
class developer(codegnan):
    def company(self):
        print("Developing the website of codegnan")
a=trainer()
b=developer()

a.company()
b.company()'''


'''class codegnan():
    def company(self):
        print("Both Working in codegnan")
        
class trainer(codegnan):
    def working(self):
        print("Trainer in Codegnan")
        self.company()
        
class developer(codegnan):
    def working(self):
        print("Developing the website of codegnan")
        self.company()
        
a=trainer()
b=developer()

a.working()
b.working()
'''



