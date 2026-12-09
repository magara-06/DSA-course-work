# writing a program to generate a triangle
for i in range(1,6):
    for j in range(i):
       print("*", end="")
    print()

print("-----------------------")
#writing a program to generate an inverted triangle
for i in range(5, 0,-1):
 print ("*" * i)

print("-------------------------")

for i in range(1, 6):
   print(" " *  (5 -i) + "* " * i)

# fibonacci series recursion

def fibb(n):
   if ( n == 1) or (n ==2 ):
      return 1
   else:
      return fibb(n - 1) + fibb( n -2)

for i in range(1,10):
   print(fibb(i))



