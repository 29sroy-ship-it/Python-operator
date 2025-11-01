print ("Enter marks got in 4 subjects")

Science = int(input("Enter your marks for Science:"))
Math = int(input("Enter your marks for Math:"))
IT = int(input("Enter your marks for IT:"))
Sociology = int(input("Enter your marks for Sociology:"))

sum = Science+Math+IT+Sociology
print ("The suma of the marks are" , sum)

average = (sum/400) * 100
print("The averege of the marks" ,average)