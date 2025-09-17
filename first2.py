'''#variable and datatype
a=3
b=4
print(a+b)
#a and b both are  variable that store any value  in which different different type value contains. 3 & 4  are value that is assigned in that variable a &b.
#strings integer floating boolean  none 
a= "1"#a is str
b=3.3 # b is floating point
c=43 # c is integer
d= False # dis bool value in which true and false returns
e= None # e is none datatype 
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))
#rules for defining variables 
#variable name can be start by  a _ or an alphabet but can't use numbers
#it only contain  numbers ,underscore and english alphabets..
#no white spaces is allowed to be used inside   a variable name..
#operators in  python 
#arithmetic   operators comparison  operator logical operator bitwise opertor assignment operator  identity opertor membership operator
#3+4=3 34 3 is operand and + and = is operators
a=2
b=6
b+=5
b-=5
print(b)
x=  5==6
print(x)
#logical operators
#truth table for "or"
print(" True  or False is:" ,True or False)
print("False  or False is :" ,False or False)
print("True  or True is:" ,True or True)
print("False  or  True is:" ,False or True)
#truth table for "and logical operators!"
print("True  and False is:",True and False)
print("True  and True is:",True and True)
print("False  and False is:",False and False)
print("False  and True is:",False and True)
#truth table for  not operators 
print("not False:",not  False)
print("not True:" ,not True)
#typefunction and  typecasting!
a=4
print(type(a))
a=str(a)
print(type(a))
a="1.2"
a=str(a)
print(a)
print(type(a))
#user can input what they want to?
a=int(input("enter your num1:"))
b=int(input("enter your num2:"))
print("number a  is:",a)
print("number b is:",b)
print("sum is ", a+b)#it concatenates not add cuz they are strings!!for add use typecasting for  that .
a=300
b=80
if(a>b):
    print("a is greater than b")
    if(a==b):
        print("the value of a and b is same and also it's datatype!")
else:
    print("a is not greater than b .b is the greatest value")   
#average of two numbers 
a=int(input("enter num1:"))
b=int(input("enter num2:"))
print("the avg is of that two num is:",(a+b)/2)
#we can use typecasting anywhere 
print("the squre of the num is:",a**b)#a is base and b is power !'''
#strings
# strings is a sequence of characterss enclosed in quotes.
# we can primarily write a string in these three ways.
# '''triple quoted'''
# "double quoted"
# 'single quoted'
# immutable can't change once created!!
name="sakshi"
name1='sakshi'
name2='''sakshi'''
name="sakshi"
nameshort=len(name)
print(nameshort)
nameshort=name[0:7]
print(nameshort)
print(name[0:5])
print(name[-4:-1])#it count backward but do not starting one if range in starting tthat is o and for last one  it is last index number
#slicing with skip value
# word="sakshiverma"
# word[1:10:2]
# print(word)it doesn't work in vs code  properly but it runs in replet in IDE'S basically 
# word="sakshiverma"
# word[1:10:2]
# 'asiem'
# word[:10:2]
# 'skhvr'
# word[0:10:]
# 'sakshiverm'
# word[:11]
# 'sakshiverma'
# word[:10]
# 'sakshiverm'
# word[0:]
# 'sakshiverma'
# also it runs in the ide's or in replit not working in my vscode don't know whyy  ?? if you know you can helpp me  
#strings methods in python!
name="sakshi verma ji"
print(name)
print(len(name))
print(name.endswith("ji"))
print(name.startswith("Saks"))#it follows case match concept.
print(name.capitalize())#only first char would be capitalize not each!!
print(name.replace("sak","aak"))
#escape sequence  characters
# sequence of characters after backslas"\"- escape sequence characters
# escape sequences characters comprise of  more than one represent one character when used within the strings.
# ex=\n,\t,\;\\ \"same print double quotes\" etc.
name='sakshi\nverma\"xyz"\ji'
print(name)
username=input("enter your name:",)
print("good afternoon:",username)
print(f"good afternoon:{username}\n")
letter='''congratulations!🧨🧨✨✨🎉🎊🎁🎀
dear sir/madam
you're selected  for as an intern
enjoy your journey! 
thankyou!
date
'''
print(letter)
print(letter.replace("sir/madam","sakshi berma").replace("date","25 September 2025"))#chaining of methods in strings python!
#write a program to detect double space in string.
name="hey there my name is sakshi verma hope you're familier  with my name !"
print(name.find(" "))# it returs basically indexing of the strings.
#if there is a value that you want to find that is not available in that particular strings it returns -1
print(name.find("      ")) #it shows -1 hm gotit 
print(name.replace(" ",""))
print(name) # these all method doesn't change it's original value cuz they are immutable!