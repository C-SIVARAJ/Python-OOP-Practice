class Employee:
    pay_raise = 1.07
    empCount = 0
    def __init__(self,first,last,salary):
        self.first = first
        self.last =  last
        self.salary = salary
        self.email = first + "." + last + "@raj.com"  
        Employee.empCount +=1
    # a class method
    def fullName(self):
        return "{} {}".format(self.first,self.last)    
    def apply_raise(self):
        self.salary = int(self.salary * self.pay_raise)   
        return self.salary 
print(Employee.empCount)
emp_1 = Employee('C','SIVARAJ',1000000)
emp_2 = Employee('HARI','CHARAN',15000000)
print(emp_1.empCount)
print(emp_1.email)
print(emp_2.email)
print(emp_1.fullName())
print(emp_2.fullName())
print(emp_1.apply_raise())
emp_1.pay_raise = 1.75
print(emp_1.apply_raise())
print(emp_2.apply_raise())
print(Employee.pay_raise)
Employee.pay_raise = 1.99
print(Employee.pay_raise)
print(emp_1.apply_raise())
print(emp_2.apply_raise())








