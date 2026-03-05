#Right a program to generate remarks for awarding middle school children. Use your own remarks at least 4 based on 4 subjects.
#Allow the users to enter individual subject marks.
#The grading is being provided as per the total marks.
#Find((Find total marks,average))
    
#Find((Find total marks,average))
"""
>400 
>300 
>200 
>100 
<=100 Repeat exam
"""
Eng = int(input("Enter your English marks here"))
Math = int(input("Enter your Math marks here"))
Arts = int(input("Enter your Arts marks here"))
Science = int(input("Enter your Science marks here"))
Total = (Eng+Math+Arts+Science)
Average = (Total/4)
print(Total)
print(Average)
if Total >=400:
    print("Excellent")
elif Total >=300:
    print("Good")  
elif Total >=200:
    print("Average") 
elif Total >=100:
    print("Fair")
else :
    print("Repeat exam")        
