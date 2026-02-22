name = input("enter student name : ")
m1 = int(input("enter mark 1 : "))
m2 = int(input("enter mark 2 : "))
m3 = int(input("enter mark 3 : "))
 # total 
total = m1 + m2 + m3 
 # percentage 
percentage = (total/300)* 100
if percentage >=  75: 
     grade = "A" 
elif percentage >= 60 :
     grade = "B"
elif percentage  >= 40 :
     grade = "C"
else:
    grade = "F"
 
 #output
print (name)
print ("Total :", total ,"/300")
print("Percentage :", percentage ,"%")
print("Grade :",grade)