#POLYMORPHISM IS AN ABILITY OF AN OBJECT TO PERFORM DIFFRNT OPERATIONS IN DEFFERENT FORMS...
class Regression:
    def train(self,data):
        print('uses regression function to tain')
    def predict(self,data):
        print('uses regression algorithm to predict the output')
class DecisionTree(Regression):
    def train(self,data):
        print('uses Decision Tree to tain')
    def predict(self,data):
        print('uses decision Trees to predict the outpur')
reg = Regression()
reg.train('ip')
reg.predict('ip')
dt = DecisionTree()
dt.train('ip')
dt.train('ip')
    