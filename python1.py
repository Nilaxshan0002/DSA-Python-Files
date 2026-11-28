number = 4
if number % 2 ==0:
	print(number ," - Even")
else:
	print(number ," - Odd")


for i in range (1,6):
	print(i)


for i in range(1, 11):
    if i % 2 == 0:
        print(i, " - even")
    else:
        print(i, " - odd")


def first():
    print("Hello")

first()


def odd_even():
    for i in range(1, 11):
        if i % 2 == 0:
            print(i, "- even")
        else:
            print(i, "- odd")

odd_even()


def grade_tracker():
    marks = 67
    if marks >= 75 and marks <= 100:
        print("D")
    elif marks >= 60 and marks <= 74:
        print("M")
    elif marks >= 40 and marks <= 59:
        print("P")
    else:
        print("F")

grade_tracker()