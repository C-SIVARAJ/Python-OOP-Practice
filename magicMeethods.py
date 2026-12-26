# magic Method
#magic methods are the special methods declared usind double underscores (__) and are used to custumize the behaviour of the objects when built-in operations are performed.
class Student:
    #__init__ is a magic method
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def __str__(self):
        return f"name:{self.name}"
    def __repr__(self):
        return f"Name:{self.name} Marks:{self.marks}"
    def __add__(self, other):
        return self.marks + other.marks
    def __eq__(self, value):
        return self.marks == value.marks
s1 = Student('raju',99)
s2 = Student('mark',98)
print(s1)
print(repr(s1))
print(s1 + s2)
print(s1 == s2)
     