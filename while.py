# while statement

# spam =0
# if spam < 5:
#     print('this is a spam!')
#     spam = spam + 1

# print('in while statement..')

# while spam < 5:
#     print('this is a spam..!')
#     spam = spam + 1


name = ''

# while True:
#     print('enter your name:')
#     name = input()
#     if name == 'dev':
#         break    
# print('Thank You!')

while True:
    print('Enter your name?')
    name = input()
    if name != 'dev':
        continue
    print('Hello dev. What is a password (it is a fish)?')
    password = input()
    if password == 'swordfish':
        break
print('Access Granted..!')