# static Methods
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
    @staticmethod
    def is_valid_salary(salary):
         if salary > 0:
              return True
         else:
              return False
emp_1 = Employee('C','SIVARAJ',1000000)
emp_2 = Employee('HARI','CHARAN',15000000)
print(emp_1.is_valid_salary(emp_1.salary))
print(emp_1.is_valid_salary(-200000))

