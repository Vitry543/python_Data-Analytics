# File Handling:

# write()
'''a=open("test.txt", "w")
a.write("Hello World")
a.close()'''

'''a=open("test.txt","w")
a.write("Sanjay")
a.close()'''

# append()
'''a=open("test.txt", "a")
a.write("Hello world")
a.close()

a=open("test.txt","a")
a.write("\t This is a test file")
a.close()'''

'''a=open("test.txt","a")
a.write(input())
a.close()'''

'''a=open("test.txt","w")
a.write(input("data"))
a.close()'''

'''a=open("test.txt","w")
b=input("Enter the data: ")
a.write(b)
a.close()'''



'''a=open("test.txt","w")
b=input("Enter the data: ")
a.write(b)
a.close()'''

# readlines()
'''a=open("test.txt")
# print(a.read()) # It will display entire content of the file.
# print(a.readline()) # it will display first line of the file.
# print(a.read(6)) # it will display first 6 characters of the file.
# print(a.readlines()) # it will display all the lines of the file in list format.
'''

# writelines()--> It makes every object side by side
# a=["uday", "Sanjay", "Sai Krishna", "Charan", "Mohan"]
'''b=open("text.txt","w")
b.writelines(a)
b.close()'''

# join method
'''b=open("text.txt","w")
b.writelines("\n".join(a))
b.close()
'''

# file accessing
'''a=open("datatypes.py")
print(a.read())'''

# '''a=open(r"C:\Users\Usha Biratthi\Downloads\codegnan\python\conditions(if-elif-else).py")
# print(a.read())'''

# a=open(r"C:\Users\Usha Biratthi\Downloads\codegnan")
# print(a.read())

