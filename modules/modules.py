# difference between Module, Library and package
# Module: 
# --> A module is single python file it consists of python core
# --> It contains functions, classes, and variable
# --> Ex of modules such as math.py, random.py, and mymodule.py

# Package:
# --> A Package is a collection of modules.
# --> It contains __init__.py file
# --> Ex of package such as numpy, pandas, AND DJANGO

# Library:
# --> A Library can consist of both modules and packages
# --> ex of Library such as numpy, pandas, and matplotlib
# --> 

#### NOTE:
# --> Every python file is a module and "import" is a keyword
# --> Every python file is saved internally with variable name as "__main__"
# --> 


'''def greetings(name):
    print("Greeting ",name)'''
    
'''a=3
b=4
print(a+b)'''

'''fname = input("first name: ")
lname = input("Last name: ")
print((fname+" "+lname).title())'''

'''details = {"names":["harsha","Sai","Pooja"],
           "marks":[70,80,90]}'''

'''if __name__ == "__main__":
    a=[10,20,30,40,50]
    a.append("code")
    a.extend("code")
    print(a)'''

'''def dummy():
    if __name__ == "__main__":
        print("This program is run as script")
    else:
        print("This program is run as module")
dummy()'''


