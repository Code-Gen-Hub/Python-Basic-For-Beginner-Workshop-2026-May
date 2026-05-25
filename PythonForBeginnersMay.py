# Comment - Used to take note

# 1.1 Variable
myname = 'Connie' # variable_name = value
_my123name_123_ = 'Ali'
name = 'Mary'
Name = 'Jason'

# 1.2 Data Types
sentence = 'I am Connie!!% :) 83749' # string
age = 20 # integer - whole number
price = 29.0 # float - always have decimal place
is_student = True # boolean - only have true or false

# 1.3 Input & Output
print(sentence)
print(age)

username = input('Please enter your username: ')
print(username)

# 2.1 Arithmetic Operators
print(10 + 5) # addition
print(10 - 5) # subtraction
print(10 * 5) # multiplication
print(10 / 2) # division
print(10 // 2) # floor-division

# 2.2 Comparison Operators
print(10 == 10) # equal to
print(10 != 10) # not equal to
print(10 > 5) # greater than
print(10 >= 10) # g.t equal to
print(10 < 5) # less than
print(10 <= 5) # l.t equal to

# 3. Conditional Statement
a = 21
b = 20

if a > b:
  print('yes')
elif a == b:
  print('meh')
else:
  print('no')

# mini project: password checker system
registered_password = 'connie123456'
sign_in_password = input('Please enter your password: ')

if sign_in_password == registered_password:
  print('Logged In Successfully!')
else:
  print('Logged In Failed!')
