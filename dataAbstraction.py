# data abstration is the process of specifying the essential details and hiding the complex implementation details...
'''
 an ML system has two functions train and predict but each algorith uses different traing and predicting function to be trained and produce the output.
 python provides abc module to implement the data Abstraction.
'''
from abc import ABC,abstractmethod
class ML(ABC):
    def train(self,data):
        pass
    def predict(self,data):
        pass
class Regression(ML):
    def train(self,data):
        print('uses regression function to be trained')
    def predict(self,data):
        print('uses regression function to predict the data')
class DecisionTree(ML):
     def train(self,data):
            print('uses decision trees to be trained')
     def predict(self,data):
            print('uses decition trees to predict the data')
reg = Regression()
reg.train('ip')
reg.predict('ip')
dt = DecisionTree()
dt.train('ip')
dt.predict('ip')

