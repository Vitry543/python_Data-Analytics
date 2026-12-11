# oops syntax
# day 41
'''class classname():
    # attributes
    name = "codegnan"
    year = 2018
    def fname(method_name):
        print("Statements............")
a=classname()
print(dir(a))
a.fname()'''

# class declaration
'''class details():
    name = "Sai"
    age = 22
    place = "Vzg"
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.display()'''


# day42

# object instantiation
'''class details():
    def data(self,name,age,place):
        self.name = name
        self.age = age
        self.place = place
        
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.data("Rajesh", 43, "vzg")
a.data("Sai",43,"vaj")
a.display()
a.data("Mani", 43, "vjw")
a.display()

b=details()
b.data("Rajesh", 43, "vzg")
b.display()'''



# constructor : __init__ & __new__
'''class details():
    def __init__(self,name,age,place):
        self.name = name
        self.age = age
        self.place = place
    def display(self):
        # return self.name,self.age,self.place
        print(self.name,self.age,self.place)
a=details("Mani",22,"Hyd")
print(dir(a))
# print(a.display())
a.display()

class details():
    def __init__(self,name,age,place):
        self.name = name
        self.age = age
        self.place = place
        print(self.name,self.age,self.place)
a=details("Mani",22,"Hyd")
print(dir(a))'''

# user run time input
# Method 1
'''class details():
    def __init__(self,name,age,place):
        self.name = name
        self.age = age
        self.place = place
    def display(self):
        print(self.name,self.age,self.place)
name = input()
age = int(input())
place = input()
a=details(name,age,place)
print(dir(a))
a.display()

# Method 2
b=details(input(),int(input()),input())
print(dir(b))
b.display()'''

'''# method 3
class details():
    def __init__(self):
        self.name = input()
        self.age = int(input())
        self.place = input()
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.display()'''


# difference between _ and __
#--> when user wants to create a variable with __ our python interpreter treats it as a special variable to avoid name conflits with methods and inner classes.

'''class employee1():
    def __init__(self):
        self.name = "Mani"
        self._mailid = "mani@gmail.com"
        self.__salary =  10000 #private
class employee2():
    def __init__(self):
        self.name = "Sai"
        self._mailid="sai@gmail.com"
        self.__salary = 20000
class employee3():
    def __init__(self):
        self.name = "Jai"
        self._mailid = "jai@gmail.com"
        self.__salary = 20000

a=employee1()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee1__salary)

a=employee2()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee2__salary)

a=employee3()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee3__salary)'''

'''class Employee:
    def __init__(self, name, mailid, salary):
        self.name = name
        self._mailid = mailid
        self.__salary = salary

emp1 = Employee("Mani", "mani@gmail.com", 10000)
emp2 = Employee("Sai", "sai@gmail.com", 20000)
emp3 = Employee("Jai", "jai@gmail.com", 20000)

print(emp1.name, emp1._mailid, emp1._Employee__salary)
print(emp2.name, emp2._mailid, emp2._Employee__salary)'''



