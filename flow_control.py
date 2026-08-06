# boolean value | comparison operators | boolean operators

# boolean value T and F / true and false

# boolean operator
# == Equal to
# != Not equal to
# <  Less than
# >  Greater than
# <= Less than or equal to
# >= Greater than or equal to

# boolean values
# True and False

# Boolean Operators
# and 
# or
# not
print(4==4)

# ----  All of the below code run in python IDLE SHELL 3.12  ----------

42 ==42
True
2 != 3
True
2 == 3
False
2 != 2
False
'hello' == 'hello'
True
'hello' == 'Hello'
False
true == true
Traceback (most recent call last):
  File "/usr/lib/python3.12/idlelib/run.py", line 580, in runcode
    exec(code, self.locals)
  File "<pyshell#6>", line 1, in <module>
NameError: name 'true' is not defined. Did you mean: 'True'?
True == True
True
True == False
False
 4 == 4.0
 
SyntaxError: unexpected indent
4 == 4.0
True
4 == '4'
False
4 < 5
True
4 > 5
False
4 < 4
False
4 > 4
False
age = 20
age <= 10
False
age >= 10
True
# boolean operators
True and True
True
True and False
False
True or True
True
True or False
True
False or False
False
not True
False
not not True
True
not not not True
False
not not not not True
True
not not not not not True
False
(4<5) and (4>5)
False
(4<4) and (4>4)
False
(4<4) or (4>4)
False
(4<4) or (4>=4)
True
2 + 2 == 4
True



2 + 2 == 4 and not 2 + 2 == 5 and 2 * 2 == 2 + 2
True
2 + 2 == 4 and 2 + 2 == 5 and 2 * 2 == 2 + 2
False
2 + 2 == 4 and or 2 + 2 == 5 and 2 * 2 == 2 + 2
SyntaxError: invalid syntax
2 + 2 == 4 or 2 + 2 == 5 and 2 * 2 == 2 + 2
True
2 + 2 == 4 or 2 + 2 == 5
True
2 + 2 == 5 and 2 * 2 == 2 + 2
False
2 + 2 == 4 or False
True
True and 2 * 2 == 2 + 2
True
2 + 2 == 4 not 2 + 2 == 5 and 2 * 2 == 2 + 2
SyntaxError: invalid syntax
2 + 2 == 4 or not 2 + 2 == 5 and 2 * 2 == 2 + 2
True