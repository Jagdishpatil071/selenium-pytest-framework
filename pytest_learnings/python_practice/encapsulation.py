"""This file is created to learn encapsulation"""
# class Person:
#     def __init__(self, name, age):
#         self.name = name 
#         self._age = age

#     def display_info(self):
#         print(f"Name : {self.name}, Age: {self._age}")

# person = Person("jagdish", 27)
# person.display_info()

# print(person.name)
# print(person._age)


# class BankAccount:
#     def __init__(self, owner , balance):
#         self.owner = owner
#         self.__balance = balance #Private variable

#     def deposite(self, amount):
#         self.__balance +=amount


#     def widraw(self, ammount):
#         if ammount <= self.__balance:
#             self.__balance -= ammount
#         else:
#             print("insufficient balance")

#     def get_balance(self):
#         return self.__balance
    
# acc = BankAccount("jagdish", 2500)

# acc.deposite(2500)
# current_balance = acc.get_balance()
# print("Current balance:", current_balance)


# class Student:

#     def __init__(self, name):
#         self.__name = name


#     def get_name(self):
#         return self.__name
    
#     def set_name(self, name):
#         if len(name) > 1:
#             self.__name = name
#         else:
#             print("Name is too short")


# student = Student("Jagdish")
# print("Student name :",student.get_name())
# student.set_name(name="abc")

# print("Updated student name :", student.get_name())        

"""🏦 Mini Project: Bank Account (Encapsulation in Action)
🔸 Goal:

Protect the account balance (can’t access or modify directly)

Allow controlled operations (deposit, withdraw, check balance)

Validate inputs safely"""

# class BankAccount:

#     def __init__(self, owner,  balance):
#         self.__balance = balance
#         self.owner = owner

#     def get_balance(self):
#         return self.__balance
    
#     def deposit_money(self, money):
#         if money < 0 :
#             print("Cant add into the accound as amount is 0")

#         else:
#             self.__balance += money
#             print(f"{money}Money deposited succesfully total fund is {self.__balance} ")

#     def widraw_money(self, amount):
#         if amount <=0 :
#             print("cannot widraw the ammount as o ")

#         elif amount > self.__balance:
#             print("insuffucient balance")

#         else:
#             self.__balance -= amount

#             print(f" Ammount {amount} widraw , remaining balance is {self.__balance}")

# acc = BankAccount("jagdish", 2000)
# current_balance = acc.get_balance()
# print("Current balance is : ", current_balance)

# acc.widraw_money(amount=1000)
# acc.deposit_money(500)



class Employee:

    def __init__(self, name , salary):
          self.name = name
          self.__salary = salary

    def set_salary(self, amount):
        if amount > 0:
            print("Unable to update salary as ammount is zero")
        else:
             self.__salary += amount
             print(f"{amount} salary updated succesfuly")

    def get_salary(self):
        return self.__salary
    
    def apply_raised(self, percent):
         if percent > 0:
            self.__salary += self.__salary * (percent / 100)
            print(f"Salary Incresed by {percent} % New salary is {self.__salary}")



emp = Employee("jagdish", 100)

crt_slt = emp.get_salary()
print("curreent salary is :", crt_slt)


         
    


        
          

        


        
        