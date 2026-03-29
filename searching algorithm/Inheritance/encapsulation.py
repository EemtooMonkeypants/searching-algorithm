# class BankAccount():
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.__balance = balance #private attribute
#     def get_balance(self):
#         return(self.__balance)
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print("amount deposited successfully")
#         else:
#             print("invalid amount")
#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("insufficient balance")
# account1 = BankAccount("Aurna", 5000)
# print(account1.get_balance())
# account1.deposit(500)
# print(account1.get_balance())
# account1.withdraw(300)
# print(account1.get_balance())
# print(account1.__balance)

class User():
# hidden variable
    __password = "Abc@123"
    def __init__(self, name, email, username):
        self.name = name
        self.email = email
        self.username = username
        
    def getPassword(self):
        return self.__password

    def setPassword(self):
        old_password = input("Enter your old password - ")
        if old_password == self.__password:
          new_password = input("Enter your new password - ")
          self.__password = new_password

        else:
          print("Please enter the correct password.")
testing = User("Aurna", "abcd@gmail.com", "aurna_sen")
print(testing.name)
# print(testing.__password)
print(testing.getPassword())

