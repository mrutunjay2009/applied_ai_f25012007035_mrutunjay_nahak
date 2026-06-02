name=(input("Enter the student's name: "))
a=int(input("Enter the mark of the 1st subject:"))
b=int(input("Enter the mark of the 2nd subject:"))
c=int(input("Enter the mark of the 3rd subject:")) 
d=int(input("Enter the mark of the 4th subject:"))
e=int(input("Enter the mark of the 5th subject:"))
total=a+b+c+d+e
percentage=(total/500)*100
print("student name:-",name)
print("Total marks:-",total)
print("Percentage:-",percentage)