# PYTHON INHERITANCE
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
class Developer(Employee):
    def __init__(self,first,last,salary,pro_lang):
        super().__init__(first,last,salary)
        self.pro_lang = pro_lang
class Manager(Employee):
     def __init__(self,first,last,salary,employees = None):
            super().__init__(first,last,salary)
            if employees == None:
                 self.employees = []
            else:
                 self.employees = employees
     def add_emp(self,emp):
          if emp not in self.employees:
               self.employees.append(emp)
     def rem_emp(self,emp):
          if emp in self.employees:
               self.employees.remove(emp)
     def print_emps(self):
          for emp in self.employees:
               print('-->', emp.fullName())
emp_1 = Employee('C','SIVARAJ',1000000)
emp_2 = Employee('HARI','CHARAN',15000000)
print(emp_1.fullName())
print(emp_1.apply_raise)
print(emp_2.fullName())
print(emp_2.apply_raise())
dev_1 = Developer('PAWAN','KALYAN',400000000,'PYTHON')
dev_2 = Developer('CHIRU','BOSS',400000000,'JAVA')
print(dev_1.fullName())
print(dev_1.apply_raise)
print(dev_2.fullName())
print(dev_2.apply_raise())
print(dev_1.pro_lang)
print(dev_2.pro_lang)
mgr_1 = Manager('SIVA','KUMAR',3605005000,)
print(mgr_1.fullName())
mgr_1.print_emps()
mgr_1.add_emp(emp_1)
mgr_1.add_emp(emp_2)
mgr_1.print_emps()
mgr_1.rem_emp(emp_1)
mgr_1.print_emps()
print(isinstance(mgr_1,Employee))



