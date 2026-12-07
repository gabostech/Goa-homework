# 1) ყველა შედარების ოპერატორი და მაგალითები

# == (ტოლია)
print(5 == 5)      # True
print(10 == 7)     # False

# != (არ არის ტოლი)
print(5 != 3)      # True
print(8 != 8)      # False

# > (მეტია)
print(10 > 5)      # True
print(3 > 7)       # False

# < (ნაკლებია)
print(4 < 9)       # True
print(8 < 2)       # False

# >= (მეტია ან ტოლია)
print(7 >= 7)      # True
print(5 >= 8)      # False

# <= (ნაკლებია ან ტოლია)
print(6 <= 6)      # True
print(9 <= 4)      # False


# 2) ლოგიკური ოპერატორები

# and - True იქნება მხოლოდ მაშინ, როცა ორივე პირობა True არის
print(True and True)    # True
print(True and False)   # False

# or - True იქნება, თუ ერთ-ერთი პირობა მაინც True არის
print(True or False)    # True
print(False or False)   # False

# not - მნიშვნელობას საპირისპიროდ ცვლის
print(not True)         # False
print(not False)        # True


# 3) მომხმარებლის სიმაღლის შედარება

my_height = 135

user_height = int(input("შეიყვანეთ თქვენი სიმაღლე სანტიმეტრებში: "))

print(user_height > my_height)


# 4) რატომ გამოიტანს False-ს

num1 = "21"
num2 = 21

print(num1 == num2)     # False, რადგან ერთი string-ია და მეორე integer


# 5) გვარების შედარება

my_surname = "ჩაჩანიძე"

user_surname = input("შეიყვანეთ თქვენი გვარი: ")

print(my_surname == user_surname)

# 6) რას გამოიტანს?


print(False or True and True and False)   # False

print(True and False or False or True)    # True