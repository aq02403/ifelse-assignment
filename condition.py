'''ques01=write a program to calculate the electricity bill using if statement.
 units                  price
 first 100 unit          no charge
 next 100 unit            rs 5 per unit
 after 200 unit            rs 10 per unit'''


units=int(input("enter the units="))
bill=0
if(units<=100):
    bill=0
    print("bill=",bill)
if(units>100 and units<200):
    units=units - 100
    bill=units*5
    print("bill=",bill)
if(units>200):
    units=units-100
    bill=units*10
    print("bill",bill)
    
    
''' ques 2= write a program to accept percentage from user and display the grade according to the 
            the following criteria.
    marks                grade
   >90                    a
   >80 and <=90           b
   >=60 and <=80          c
   below 60               d'''

marks=int(input("enter the marks="))
if(marks>90):
    print("A grade")
if(marks>80 and marks<=90):
    print("B grade")
if (marks>=60 and marks <= 80):
     print("C grade")
if(marks<60):
    print("D grade")
    
#ques3= accept the age of 4 people and display the youngest one?

a=int(input("enter the age="))
b=int(input("enter the age="))
c=int(input("enter the age="))
d=int(input("enter the age="))
if(a<b and a<c and a<d):
    print(" a is youngest.")
if( b<a and b<c and b<d):
    print(" b is youngest.")
if(c<a and c<b and c<d):
    print(" c is youngest.")
if(d<a and d<b and d<c):
    print(" d is youngest.")

''' ques4= a company decided to give the bonus to employee according to following criteria.
   time period of service                      bonus
    more than 10 years                          10%
    >=6 and <=10                                8%
    less than 6 years                           5%'''
    
years=int(input("enter the years="))
salary=int(input("enter the salary="))
if(years>10):
    salary=salary*(10/100)
    print("salary=",salary)
if(years>=6 and years<=10):
    salary=salary*(8/100)
    print("salary=",salary)
if(years<6):
    salary=salary*(5/100)
    print("salary=",salary)
    
"""ques5= accept three numbers from the user and display the second largest number"""

a=int(input("enter the 1st number="))
b=int(input("enter the 2nd number="))
c=int(input("enter the 3rd number="))

if(a>b and a>c):
    print("a is largest.")
if(b>a and b>c):
    print("b is largest.")
if(c>a and c>b):
    print("c is largest")
    
"""
ques6= accept the marked price from the user and calculate the net amount as(marked price-discount)
to pay according to following criteria:

marked price                        discount
>10000                               20%
>7000 and <=10000                    15%
<=7000                               10%

"""
marked_price=int(input("enter the amount="))
discount=0
if(marked_price>10000):
    discount=marked_price*(20/100)
    marked_price=marked_price-discount
    print("marked_price=",marked_price)
if(marked_price>7000 and marked_price<=10000):
    discount=marked_price*(15/100)
    marked_price=marked_price-discount
    print("marked_price=",marked_price)
if(marked_price<=7000):
    discount=marked_price*(10/100)
    marked_price=marked_price-discount
    print("marked_price=",marked_price)
    
"""
ques7 = Accept the marks of english,math,science and social science and display the stream 
        according to following.
    
    marks                                     stream
all subject more than 80 marks            science stram
english>80  math ,science>50               commerce stream
english>80 and social studies>80           humanities

"""

english=int(input("enter the english marks="))
math=int(input("enter the maths marks="))
science=int(input("enter the science marks="))
social_studies=int(input("enter the social studies marks="))

if(english and math and science and social_studies > 80):
    print("SCIENCE STREAM")
elif(english> 80 and math and science > 50):
    print("COMMERCE STREAM")
elif(english and social_studies >80):
    print("HUMANITIES STREAM")
    
""" 
ques8= write a program to display "hello" if a number entered by user is a muliple
           of five,otherwise print "bye"
           
"""

number=int(input("enter the numner="))
if(number%5==0):
    print("hello")
else:
    print("bye")  
    
"""
ques9= write a program to check whether the last digit of a number enterd by user is divisible
           by 3 or not?

"""

number=int(input("enter the number="))
last_digit=number%10
if(last_digit%3==0):
    print("yes last digit is divisible by 3")
else:
    print("not divisible by 3")
    
"""ques10= write a program to check whether a number entered is three digit number or not?"""

number=int(input("enter the number="))
if(number>99 and number<1000):
    print("given number is 3 digit number.")
else:
    print("given number is not 3 digit number")