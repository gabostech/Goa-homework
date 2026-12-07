

s1 = "123"
i1 = int(s1)
print("1) value:", i1, "type:", type(i1))


s2 = "3.7"
f2 = float(s2)
i2 = int(f2)
print("2) as int:", i2, "type:", type(i2))
print("   as float:", f2, "type:", type(f2))


age = "12"
if isinstance(age, str):
    age = int(age)
print("3) age value:", age, "type:", type(age))


a = int(input("4) შეიყვანე პირველი რიცხვი (integer): "))
b = int(input("   შეიყვანე მეორე რიცხვი (integer): "))

print('4) a + b =', a + b)
print(' a - b =', a - b)
print(' a * b =', a * b)
print('  a / b =', a / b)   
print('  a // b =', a // b) 
print('   a % b =' , a %  b)
print('  a ** b =', a ** b)