# 1

def greet(name = "Guest"):
    print("Hello,", name)
greet("gabrieli")

# 2

def square(number = 2):
    print(number * number)
square(5)

#3

def calculatePrice(price, discount = 0):
    print(price - discount)
calculatePrice(100,20)

#4

def getGrade(score):
    if 90 <= score <= 100:
        return "A"
    elif 80 <= score <= 89:
        return "B"
    elif 70 <= score <= 79:
        return "C"
    elif 60 <= score <= 69:
        return "D"
    else:
        return "F"


