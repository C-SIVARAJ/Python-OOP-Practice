#python object oriented programming
#employee class 
class Employee:
    def __init__(self,first,last,salary):
        self.first = first
        self.last =  last
        self.salary = salary
        self.email = first + "." + last + "@raj.com"  
    # a class method
    def fullName(self):
        return "{} {}".format(self.first,self.last)        
emp_1 = Employee('C','SIVARAJ',1000000)
emp_2 = Employee('HARI','CHARAN',15000000)
print(emp_1.email)
print(emp_2.email)
print(emp_1.fullName())
print(emp_2.fullName())



