# polymorphism

# operator overloading
# allows the same operator to perform different operations depending upon the object it will change its behaviour

'''a=3
b=6
print(a+b)
print(a.__add__(b))
print(a.__add__(10))
print(a.__sub__(1))
print(a.__mul__(2))
# print(a.__div__(2))
print(a.__pow__(2))
print(a.__ge__(1))
print(a.__le__(2))

print(a.__eq__(3))


a=[1,2,3,4,5];b=[6,7,8,9,10]
print(a+b)
print(a.__add__(b))
print(a.__getitem__(4))
print(b.__getitem__(2))

a="code";b="gnan"
print(a+b)
print(a.__add__(b))
a="Pooja";b="ch"
print(a.__add__(" " + b))
print(a.__add__(" " +b).title())
print("hello".__add__(" "+"python"))'''


# operator overriding
'''class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b = b
x=A(5)
y=B(4)
print(x+y)
x=5
y=3
print(x+y)

# class A():
#     def __init__(self,a):
#         self.a=a
#     def __add__(self,value):
#         print(self.a*value.b)
# class B():
#     def __init__(self,b):
#         self.b = b
# x=A(5)
# y=B(4)
# x+y
'''

# method overloading

'''class new():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print("the sum is ",a+b+c)
        elif a!=None and b!=None:
            print("The product is",a*b)
        else:
            print("the program ends")
x=new()
x.sum()
x.sum(2,3)
x.sum(3,4,5)'''


'''class new():
    def sum(self,a=0,b=0,c=0):
        if a!=b!=c!=0:
            print("the sum is ",a+b+c)
        elif a!=b!=0:
            print("The product is",a*b)
        else:
            print("the program ends")
x=new()
x.sum()
x.sum(2,3)
x.sum(3,4,5)

class new():
    def sum(self,a=3,b=4,c=5):
        if a!=4 and b!=3 and c!=4:
            print("the sum is ",a+b+c)
        elif a!=4 and b!=3:
            print("The product is",a*b)
        else:
            print("the program ends")
x=new()
x.sum()
x.sum(2,3)
x.sum(3,4,5)'''

# Method Overriding
'''class Animal():
    def speak(self):
        print("Animal can make sounds")
class Dog():
    def speak(self):
        print("Dogs can Bark")
a=Animal()
b=Dog()
a.speak()
b.speak()'''

'''class BMW():
    def model(self):
        print("BMW Model car")
class Benz():
    def model(self):
        print("Benz MOdel car")
a=BMW()
b=Benz()
a.model()
b.model()'''



