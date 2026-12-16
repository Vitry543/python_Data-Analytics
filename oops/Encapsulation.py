# Encapsulation

# combines multiple units into single unit is known as a Encapsulation

# 3 Types of Encapsulation
# 1.Public
# 2.Protected
# 3.Private


# publicdata
'''class A():
    publicdata = 100
    def method1(self):
        print(self.publicdata)
class B(A):
    def method2(self):
        print(self.publicdata)
obj = B()
print(dir(obj))
obj.method1()
obj.method2()'''

# _Protected data
'''class A():
    _data = 1000
    def method1(self):
        print(self._data)
class B(A):
    def method2(self):
        print(self._data)
obj = B()
print(dir(obj))
obj.method1()
obj.method2()
print(obj._data)'''


# __private
'''class A():
    __data = 1000
    def method1(self):
        print(self.__data)
        # print(self._A__data)
class B(A):
    def method2(self):
        print(self._A__data)
obj = B()
print(dir(obj))
obj.method1()
obj.method2()'''

# Public
class Brand():
    color = "Blue"
    brands = "IQOO"
    def method1(self):
        pass
class colors(Brand):
    def method2(self):
        print(self.brands)
        print(self.color)

obj = colors()
obj.method1()
obj.method2()

# protected
class Brand():
    _color = "Blue"
    _brands = "IQOO"
    def method1(self):
        pass
class colors(Brand):
    def method2(self):
        print(self._brands)
        print(self._color)

obj = colors()
obj.method1()
obj.method2()

# private
class Brand():
    __color = "Blue"
    __brands = "IQOO"
    def method1(self):
        print(self.__brands)
        print(self.__color)
class colors(Brand):
    def method2(self):
        print(self._Brand__brands)
        print(self._Brand__color)

obj = colors()
obj.method1()
obj.method2()

