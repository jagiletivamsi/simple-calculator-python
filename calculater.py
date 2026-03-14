num1=int(input("Enter the first number:"))
num2=int(input("Enter the second number:"))
again=True
print("CHOOSE THE OPTION.....")
print("1.ADD")
print("2.SUBSTRACT")
print("3.MULTIPLICATION")
print("4.MODULUS")
while again:
    choice=int(input("Enter your choice:"))
    if choice ==1:
      print("ADDITION :",num1+num2)
    elif choice==2:
      print("SUBSTRACTION:",num1-num2)
    elif choice==3:
      print("MULTIPLICATION:",num1*num2)
    elif choice ==4:
      print("MODULUS:",num1%num2)
    else :
      print("invalid option....")
    again=input(print("[yes:RUN AGAIN]___[no:EXIT]:"))
    if again.lower()=='yes':
      continue
    else:
      break 