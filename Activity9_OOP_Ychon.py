# ACTIVITY 8: OBJECT-ORIENTED PROGRAMMING
# Name: Ychon
# ID: TUPM-26-1871
# Section: BSECE-1B

# 1. CREATING A CLASS AND OBJECT

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        return f"{self.year} {self.brand} {self.model}"


my_car = Car("Toyota", "Corolla", 2022)

print("\n1. CLASS AND OBJECT")
print(my_car.display_info())


# 2. ENCAPSULATION

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful!")

    def get_balance(self):
        return self.__balance


account = BankAccount("Ychon", 1000)

print("\n2. ENCAPSULATION")
account.deposit(500)
print("Account Owner:", account.owner)
print("Current Balance:", account.get_balance())
# 3. INHERITANCE

print("\n3. INHERITANCE")

class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print("Animal makes a sound.")


class Dog(Animal):
    def make_sound(self):
        print(self.name, "says: Woof!")


dog = Dog("Buddy")
dog.make_sound()


# 4. POLYMORPHISM

print("\n4. POLYMORPHISM")

class Cat(Animal):
    def make_sound(self):
        print(self.name, "says: Meow!")


animals = [Dog("Buddy"), Cat("Milo")]

for animal in animals:
    animal.make_sound()


# 5. OPERATOR OVERLOADING

print("\n5. OPERATOR OVERLOADING")

class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)


num1 = Number(10)
num2 = Number(20)

result = num1 + num2

print("First number:", num1.value)
print("Second number:", num2.value)
print("Sum:", result.value)
# 6. LIBRARY BOOK MANAGEMENT SYSTEM

print("\n6. LIBRARY BOOK MANAGEMENT SYSTEM")

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.available:
                    book.available = False
                    print("Successfully borrowed:", book.title)
                else:
                    print("Book is already borrowed.")
                return
        print("Book not found.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                book.available = True
                print("Successfully returned:", book.title)
                return
        print("Book not found.")

    def display_books(self):
        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(book.title, "-", book.author, "-", status)


library = Library()
library.add_book(Book("Python Basics", "John Smith"))
library.add_book(Book("Data Science", "Jane Doe"))

library.display_books()
library.borrow_book("Python Basics")
library.display_books()
library.return_book("Python Basics")
# 7. EMPLOYEE PAYROLL SYSTEM

print("\n7. EMPLOYEE PAYROLL SYSTEM")

class Employee:
    def __init__(self, name, hourly_rate, hours):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours = hours

    def calculate_salary(self):
        regular_hours = min(self.hours, 160)
        overtime_hours = max(0, self.hours - 160)

        base_salary = regular_hours * self.hourly_rate
        overtime_pay = overtime_hours * self.hourly_rate * 1.5

        return base_salary, overtime_pay


employees = [
    Employee("Ychon", 100, 170),
    Employee("Alex", 120, 150)
]

for employee in employees:
    base, overtime = employee.calculate_salary()

    print("\nEmployee:", employee.name)
    print("Hours Worked:", employee.hours)
    print("Base Salary:", base)
    print("Overtime Pay:", overtime)
    print("Total Salary:", base + overtime)
    # 8. ONLINE SHOPPING CART SYSTEM

print("\n8. ONLINE SHOPPING CART SYSTEM")

class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class ShoppingCart:
    def __init__(self):
        self.cart = {}

    def add_product(self, product, quantity):
        if quantity <= 0:
            print("Invalid quantity.")
        elif product.stock >= quantity:
            self.cart[product.name] = (
                self.cart.get(product.name, 0) + quantity
            )
            product.stock -= quantity
            print("Added:", product.name)
        else:
            print("Insufficient stock.")

    def display_cart(self, products):
        total = 0

        for product in products:
            quantity = self.cart.get(product.name, 0)

            if quantity > 0:
                subtotal = product.price * quantity
                print(product.name, "x", quantity, "=", subtotal)
                total += subtotal

        print("Total Price:", total)


products = [
    Product("Keyboard", 500, 10),
    Product("Mouse", 300, 15),
    Product("Monitor", 5000, 5)
]

cart = ShoppingCart()

cart.add_product(products[0], 2)
cart.add_product(products[1], 1)
cart.display_cart(products)