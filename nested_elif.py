# nested elif
Marks = 10

print('marks = 90 Grade A+')
print('marks = 80 Grade A')
print('marks = 70 Grade B+')
print('marks = 60 Grade B')
print('marks = 50 Grade C+')
print('marks = 40 Grade C')
print('marks = 33 Grade D')
print('Below 33 marks = Fail!')

if Marks >= 90:
    print('Grade A+')
elif Marks >= 80:
    print('Grade A')
elif Marks >= 70:
    print('Grade B+')
elif Marks >= 60:
    print('Grade B')
elif Marks >= 50:
    print('Grade C+')
elif Marks >= 40:
    print('Grade C')
elif Marks >= 33:
    print('Grade D')
else:
    print('Fail!')