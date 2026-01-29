""""Classes are use to define blueprint or prototype"""

class Calculator:
    num = 100
    
    def __init__(self,a , b ):
        """Constructor"""
        print("i am called automatically while creting objct ")
        self.first_num = a 
        self.second_num = b


    def get_data(self):
        """Helper function"""
        print("I am now execution a method in class")

    def addition(self):
        return self.first_num + self.second_num
    


obj = Calculator(2,3) #syntax to create object in python 
obj.get_data()
print(obj.num)
print(obj.addition())