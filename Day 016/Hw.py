# 1) while loop, სადაც x იწყება 1-იდან და ყოველ ციკლში ორმაგდება,
# სანამ არ გადააჭარბებს 20-ს

x = 1

while x <= 20:
      x *= 2  
print(x)

# 2) while loop, სადაც counter იწყება 5-იდან და ყოველ ციკლში იზრდება +3-ით,
# სანამ არ გახდება 20

counter = 5

while counter != 20:
   counter += 3
print(counter) 

# 3) while loop, სადაც text = "" და ყოველ ციკლში ემატება "*",
# სანამ 6 სიმბოლოდ არ გაიზრდება

text = ""

while (text) < 6:
    text += "*"

print(text)

# 4) for loop, რომელიც 1-იდან 5-მდე რიცხვებს უმატებს ერთმანეთს

sum = 0

for i in range(1, 5):
    sum += i
print(sum)

# 5) for loop, რომელიც 1-იდან 4-მდე რიცხვებს ამრავლებს ერთმანეთზე

product = 1

for i in range(1, 4):
    product *= i

print(product)