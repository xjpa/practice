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

# access

print(num_operations[0]) # accesses value of index 0

# update

num_operations[0]= "letter"  # list now has value of ['letter', 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(num_operations)

# append - add element to end of list

num_operations.append(10)
print(num_operations) # list now has value of ['letter', 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]