#CLASSMETHODS vs STATIC METHOD
class Employee:
    pay_raise = 1.06
    def __init__(self,first,last,salary):
        self.first = first
        self.last =  last
        self.salary = salary
        self.email = first + "." + last + "@raj.com"  
    # a class method
    def fullName(self):
        return "{} {}".format(self.first,self.last)
    def apply_raise(self):
            self.salary = int(self.salary * self.pay_raise)   
            return self.salary    
    @classmethod
    def set_raise(cls,amount):
        cls.pay_raise = amount
    @classmethod
    def alternative_constrtuctor(cls,str):
        first,last,salary = str.split('-')
        return cls(first,last,salary)
    
emp_1 = Employee('C','SIVARAJ',1000000)
emp_2 = Employee('HARI','CHARAN',15000000)
print(emp_1.email)
print(emp_2.email)
print(emp_1.fullName())
print(emp_2.fullName())
print(emp_1.apply_raise())
print(emp_2.apply_raise())
Employee.set_raise(1.93)
print(emp_1.apply_raise())
print(emp_2.apply_raise())
emp_str = 'faaz-khan-5000000'
emp_3 = Employee.alternative_constrtuctor(emp_str)
print(emp_3.email)
print(emp_3.fullName())







