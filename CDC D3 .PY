# class Student:
#     def __init__(self, name, age,rollno):
#         self.rollno = rollno
#         self.name = name
#         self.age = age

#     def display(self):
#              print("Name:", self.name)
#              print("Age:", self.age)
#              print("Roll No:", self.rollno)

#     def displayName(self):
#         print(f"Name: {self.name}")

# s = Student("John", 20, 101)
# s.display()
# s.displayName()


# class Bankaccount:
#     def __init__(self, balance):
#         self.balance = balance 

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("you have in Insufficient balance")
#         else:
#             self.balance -= amount
#             print("Withdrawal successful. New balance:", self.balance)

#     def getBalance(self):
#         print(f"your accountbalance is:", self.balance)

# acc = Bankaccount(1000)
# acc.getBalance()
# acc.withdraw(500)
# acc.getBalance()

# rectangle = {
#     "length": 10,
#     "width": 5
# }

# print("Length:", rectangle["length"])
# print("Width:", rectangle["width"])
# print("Area:", rectangle["length"] * rectangle["width"])
# perimeter = 2 * (rectangle["length"] + rectangle["width"])
# print("Perimeter:", perimeter)


# Base class
# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def speak(self):
#         return f"{self.name} makes a sound"

#     def info(self):
#         return f"I am {self.name}, a {self.__class__.__name__}"


# # Derived class 1
# class Dog(Animal):
#     def speak(self):  # Polymorphism: overriding speak()
#         return f"{self.name} says Woof!"


# # Derived class 2
# class Cat(Animal):
#     def speak(self):  # Polymorphism: overriding speak()
#         return f"{self.name} says Meow!"


# # Derived class 3 (inherits from both Dog and Animal features via multiple inheritance)
# class ServiceDog(Dog):
#     def __init__(self, name, task):
#         super().__init__(name)  # Call parent constructor
#         self.task = task

#     def speak(self):  # Further overriding
#         return f"{self.name} barks and is trained for {self.task}"

#     def info(self):
#         return super().info() + f", trained for {self.task}"


# # --- Demonstrating polymorphism ---
# animals = [
#     Dog("Buddy"),
#     Cat("Whiskers"),
#     ServiceDog("Rex", "guiding the blind")
# ]

# for animal in animals:
#     print(animal.speak())   # Same method call, different behavior per class
#     print(animal.info())
#     print("-" * 40)
s = input("Enter a palindrome: ") 
if s == s[::-1]:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
