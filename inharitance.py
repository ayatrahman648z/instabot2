class admin:
 while True:
           marks = int(input("enter your marks: "))
        
           if marks >= 95:
               print("very good A+")
           elif marks >= 90:
               print("very good A")
           elif marks >= 80:
               print("good B+")
           elif marks >= 70:
               print("good B")
           elif marks >= 50:
               print("improve C")
           elif marks >= 40:
               print("pass")
           elif marks <= 39:
               print("fail")
        
           choice = input("Do you want to enter again? (y/n): ")
           if choice.lower() != "y":
               break
a = admin()
