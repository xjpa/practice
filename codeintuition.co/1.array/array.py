# ---------------------------------------------------------------
# memory model
# ---------------------------------------------------------------

"""
nums references a list object
references are stored in contiguous memory
"""

a = [1,2,3,4]
b = a

print(a)
print(b) # both a and b references the same list object

# ---------------------------------------------------------------
# the problem
# ---------------------------------------------------------------

"""
imagine storing problems in lists such as below
but now we need to have longer list, like 100 scores of students to grade
or even longer than that

and we also need to access a specific score fast and perform operations
without a data structure, it becomes difficult
"""

score1 = 1
score2 = 2
score3 = 3

manual_average = (score1 + score2+ score3)/2

print(manual_average)

# ---------------------------------------------------------------
# solution
# ---------------------------------------------------------------

"""
the abstraction that solves that problem is a list data strucutre
"""

scores = (1,2,3)

average = sum(scores)/len(scores)

print(average)

# we can then reuse it

for score in scores:
    print("score in scores:",score)

# ---------------------------------------------------------------
# operations
# ---------------------------------------------------------------

"""
access, update, append, insert, delete, remove last, search, length, iterate, concatenate
"""

num_operations = [0,1,2,3,4,5,6,7,8,9]

# ---------------------------------------------------------------
# access
# ---------------------------------------------------------------

print(num_operations[0]) # accesses value of index 0

# ---------------------------------------------------------------
# update
# ---------------------------------------------------------------

num_operations[0]= "letter"  # list now has value of ['letter', 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(num_operations)

# ---------------------------------------------------------------
# append - add element to end of list
# ---------------------------------------------------------------

num_operations.append(10)
print(num_operations) # list now has value of ['letter', 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# ---------------------------------------------------------------
# insert -- adds an element at location and shifts next neighbor elements to the right
# ---------------------------------------------------------------

num_operations.insert(1, "X")
print(num_operations) # list now: ['letter', 'X', 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# ---------------------------------------------------------------
# delete
# ---------------------------------------------------------------

del num_operations[0] # del - deletes an element by index
print(num_operations) # ['X', 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# .remove()
num_operations.remove("X") # remove() - deletes an element by value
print(num_operations) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# ---------------------------------------------------------------
# pop() remove last element
# ---------------------------------------------------------------

num_operations.pop() 
print(num_operations) # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# ---------------------------------------------------------------
# search
# ---------------------------------------------------------------

# in - checks value if it exists
print(1 in num_operations) # prints True
print("X" in num_operations) # prints False

# .index() - find index of a value
print(num_operations.index(1)) # prints 0

# .count() - count occurences of a value
print(num_operations.count(2)) # prints 1

# ---------------------------------------------------------------
# length
# ---------------------------------------------------------------

 # len() - get number of elements
print(len(num_operations)) # returns 9
# we can use len() to access last value like
num1 = ["a","b","c","d"]
print(num1[len(num1)-1]) # prints "d"

# ---------------------------------------------------------------
# iterate
# ---------------------------------------------------------------

# iterate via a loop and throwaway variable (_)
for _ in num_operations:
    print(_)
# printed:
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9

# iterate via indices

print("itearting over indices")
for i in range(len(num_operations)):
    print(num_operations[i]) # prints the same as above

# ---------------------------------------------------------------
# concatenate
# ---------------------------------------------------------------

# combine 2 lists
first = [1,2,3]
second = [4,5,6]
combination = first + second
print(combination) # 1,2,3,4,5,6

# concatente list with itself 
my_list = [1,2,3]
my_list = my_list + my_list
print(my_list) # 1,2,3,1,2,3

# extend() - modify original list
first = ['a','b','c']
second = ['d','e','f']
first.extend(second)
print(first) # a,b,c,d,e,f