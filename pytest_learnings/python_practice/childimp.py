

from oops_demo import Calculator


class ChildImp(Calculator):
    """class for ingheritance"""
    num2 = 200


    def __init__(self):
        """Init fuction"""
        Calculator.__init__(self, 2, 5)
    

    def get_complete_data(self):
        """function to get complete data"""

        return self.num2+ self.num + self.addition()
    
obj = ChildImp()

print(obj.get_complete_data())
