def count_up(n):
    for i in range(n):
        yield i

for num in count_up(5):
    print(num)

######

def square_list(numbers):
    result = []
    for number in numbers:
        result.append(number * number)
    return result # Terminates function and returns the entire list

my_list = square_list([1, 2, 3])
print(my_list) # Output: [1, 4, 9]

####

def square_generator(numbers):
    for number in numbers:
        yield number * number

my_generator = square_generator([1, 2, 3])
print(my_generator) # Output: [1, 4, 9]

for square in my_generator:
    print(square)

#######

import copy

original = [[1, 2], [3, 4]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0][0] = 99

print(shallow)  # [[99, 2], [3, 4]]
print(deep)     # [[1, 2], [3, 4]]


#######

list(map(lambda i: print(i), range(5)))
