# block of code in python program

# lines of python code can be grouped together in blocks. You can tell when a block begins and ends from the indentation of the lines of code. there are three rules for blocks.

# blocks begin when the indentatin increase. 
# block can contain other blocks.
# blocks end when the indentatin decreases to zero or to a containing block's indentation

name = 'marry'
password = 12345

if name == 'marry':
    print("hello marry.")

if password == 12345:
    print('Access granted!')
else:
    print('Acess denied!: password not match')