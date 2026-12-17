# Abstraction: Hiding Unnecessary information from user is called abstraction
# 2 types of Abstrcation
# Abstract class
# Abstract Method

# Abstract Class: One or more abstract methods are called Abstract class
# Abstract Method: A Method is Declared without implementation is called Abstract Method.

'''class A():
    def method1(self):
        pass
obj = A()
obj.method1()'''


'''class A():
    def method1(self):
        print("data")
obj = A()
obj.method1()'''

'''from abc import ABC, abstractmethod
class A():
    def method1(self):
        print("Python course")
obj = A()
obj.method1()'''

'''from abc import ABC, abstractmethod
class A(ABC):
    def method1(self):
        print("Python course")
obj = A()
obj.method1()'''

'''from abc import ABC, abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        print("Python course")
obj = A()
obj.method1()'''

'''from abc import ABC, abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    def method2(self):
        print("python course")
    @abstractmethod
    def method3(self):
        pass
class B(A):
    def method1(self):
        print("MySQL")
    def method3(self):
        print("Flask")
obj = B()
obj.method1()
obj.method2()
obj.method3()'''


'''class A():
    def method1(self):
        pass
    def method2(self):
        print("python course")
    
    def method3(self):
        pass
class B(A):
    def method1(self):
        print("MySQL")
    def method3(self):
        print("Flask")
obj = B()
obj.method1()
obj.method2()
obj.method3()'''


# Pass By Value and Pass By Reference

# Pass By Value: A copy of the value is passed to the function changes made inside the function donot effect the original value
'''x=100
def data(x):
    x=10
    print("inside value is",x)
data(x)
print("Outside value is",x)'''


# Pass By Reference: The function receives a reference to the same object change made to a mutuable object can affect the original object

'''def check(a):
    a=50
    # print("Inside value is",a)
    print("Inside value is",b)
b=[10,20,30]
check(b)
print("Outside the value is",b)'''

'''def check(a):
    a[0]=50
    print("Inside value is",a)
    
b=[10,20,30]
check(b)
print("Outside the value is",b)'''

