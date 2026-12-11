#strings

# city = input("What city you are in? ")
# petname = input("What is your pet's name? ")

# print("Your band name could be " + city + " " + petname)

#datatype

__text__ = "Hello, World!"

print(type("Hello, World!"))

print(__text__[-1])

number = 123_4556_44555
print(number)

#float

print(3.14555)

#Boolean

print(type(10 > 9))

print(type(number))

#type conversion
print("11225"+str(number))

print(int("123"))

#matematical operations

print(5/3)

print(5//3)#removes the decimal part

print(5*3)#multiplication

print(5%3)#modulus

print(5**3)#exponent

#PEMDAS

print(3 * (3 + 3) / 3 - 3)

bmi = 80 / (1.75 ** 2)

print(bmi)
print(round(bmi))#rounds to nearest whole number
print(round(bmi, 2))#rounds to 2 decimal places

score = 0
score += 1
print(score)

result = "you win"

print(f"your score is {score}, so {result}")#f-string