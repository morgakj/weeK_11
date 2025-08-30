correct_pin= 2020
execute = True
attempts=0
while execute:
    user_pin =int(input("Enter yoir pin"))
    if attempts < 3:
        if user_pin == correct_pin:
             print("access granted")
             execute =False
        else:
            print("access denied")
    else:
        print("Card band")
        execute =False
    attempts+=1


students_scores  = {
    "Aisha": 95,
    "David": 82,
    "Mary": 99,
    "John": 78,
    "Sarah": 65,
    "Paul": 88,
    "Grace": 100,
    "James": 73,
    "Ruth": 84,
    "Daniel": 90,
    "Michael": 67,
    "Esther": 59,
    "Tunde": 48,
    "Ngozi": 34,
    "Chinedu": 27,
    "Hauwa": 72,
    "Ibrahim": 41,
    "Femi": 53,
    "Victoria": 68,
    "Samuel": 38,
    "justice":29,
    "jane":22
    }

A=[]
B=[]
C=[]
D=[]
E=[]
F=[]
names =list(students_scores.keys())
i=0
while i < len(students_scores):
    name= names[i]
    score = students_scores[name]
    if score >=70 and score <=100:
        A.append(name)
    elif score >=60 and score <=69:
        B.append(name)
    elif score >=50 and score <=59:
        C.append(name)
    elif score >=40 and score <=49:

        D.append(name)
    elif score>=30 and score <=39:
        E.append(name)
    else:
        F.append(name)
    i+=1
print("A:",A)
print("B:",B)
print("C:",C)
print("D:",D)
print("E:",E)
print("F:",F)


