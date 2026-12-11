#randomization

import random
import constants

random_integer = random.randint(1, 10)#gives a random integer between 1 and 10
print(random_integer)

random_float = random.random()#gives a random float number between 0 and 1
print(random_float)

random_float_uniform = random.uniform(5, 11)#gives a random float number between 5 and 11
print(random_float_uniform)

print(constants.result)

#lists
fruits = ["apple", "banana", "cherry", 123, 4.56, True, {"key": "value"}]#stores multiple items of multiple data types in a single variable
print(fruits[-2])

fruits[0] = "orange"#changes the value of the first item in the list
print(fruits)

fruits.append("kiwi")#adds an item to the end of the list
print(fruits)

fruits.insert(2, "mango")#adds an item at a specific index in the list
print(fruits)

fruits.remove("banana")#removes an item from the list
print(fruits)

fruits.pop()#removes the last item from the list
print(fruits)

fruits.reverse()#reverses the order of the list
print(fruits)

fruits_copy = fruits.copy()#creates a copy of the list
print(fruits_copy)

fruits_count = fruits.count("apple")#counts the number of occurrences of an item in the list
print(fruits_count)

fruits_index = fruits.index("cherry")#returns the index of an item in the list
print(fruits_index)

fruits.extend(["grape", "pear"])#adds multiple items to the end of the list
print(fruits)

random_fruit = fruits[random.randint(0, len(fruits)-1)]#returns a random item from the list
print(random_fruit)

print(random.choice(fruits))#returns a random item from the list

fruits.clear()#removes all items from the list
print(fruits)

