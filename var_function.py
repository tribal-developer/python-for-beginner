#print("i'm " + 30 + 'years old')  #what is the output of this line

# it give a error masseage that tell me to we can not add string to a number.

# so we can use hear variable functions like str() int() float()
name = input('enter name:')
age= input('enter age:')
print('Hi,' + name)
print("You'r " + str(age) + ' years old')
print('you will be ' + str((int(age) + 1)) + ' in a year')

# converting variables
print(str(0),  str(-3.47), int('10'), int(1.5), int(1.9), float('20'), float('20.45'))
