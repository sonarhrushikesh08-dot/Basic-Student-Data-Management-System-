
#Basic Student Data Management System 
students=[]
while True:
  print("="*40)
  print("Student Data Management Syatem".center(40))
  print("="*40)
  print(
         f"{'Add Student'.ljust(20)}:1\n"
         f"{'View Students'.ljust(20)}:2\n"
         f"{'Exit'.ljust(20)}:3\n"
        )
        
  choice=input("Enter your choice: ")
  if choice=='1':
      roll = int(input("Enter the roll number: "))
      name = input("Enter name:")
      marks = float(input("Enter marks:"))
      students.append(F"{roll},{name},{marks}")
       
      print("Student added sucessfully!")
  elif choice=='2':
    print("\nStudent Records:\n")
    
    if students:
      for s in students:
        print(s)
      else:
        print("No record found!")
  elif choice=='3':
    print("Program closed")
    break
  else:
    print("Invalid input!")
