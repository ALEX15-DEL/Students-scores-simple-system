name = input('Enter your name: ')
mark1 = int(input('Enter your first mark: '))
mark2 = int(input('Enter your second mark: '))
mark3 = int(input('Enter the third mark: '))
mark4 = int(input('Enter the fourth mark: '))

total = mark1 + mark2 + mark3 + mark4
average = total / 4
percentage = (total / 400) * 100  # Same value as average if each mark is out of 100

if percentage >= 90:
    grade = 'A'
elif percentage >= 70:
    grade = 'B'
elif percentage >= 50:
    grade = 'C'
elif percentage >= 40:
    grade = 'D'
else:
    grade = 'FAIL'

print(f'NAME: {name}')
print(f'TOTAL MARKS: {total}')
print(f'Percentage: {percentage:.1f}%')  # :.1f rounds it cleanly to 1 decimal place
print(f'GRADE: {grade}')
