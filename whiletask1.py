students_scores = {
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
     "Samuel": 38
    }

A=[]
B=[]
C=[]
D=[]
E=[]
F=[]
for student,score in students_scores.items():
    print(k,v)

#print(students_scores.keys(),type(students_scores))
#print(students_scores.items())

    if score >=70 and score <=100:

        A.append(student)
    elif score >=60 and score <=69:
        B.append(name)
    elif score >=50 and score <=59:
        C.append(name)
    elif score >=40 and score<=49:
        D.append(name)
    elif score>=30 and score <=39:
        E.append(name)
    else:
        F.append(name)

print("grade A:",A)
print("grade B:",B)
print("grade C:",C)
print("rade D:",D)
print("grade E:",E)
print("grade F:",F)
'''
a,b=(1,2)
print(a,b)
