##.Fuction Definition
def avg(): 
    a = int(input("Enter your number: "))
    b = int(input("Enter your number: "))
    c = int(input("Enter your number: "))
    d = int(input("Enter your number: "))

    average = (a + b + c + d)/3
    print(average)
    return average

def add():
    a = int(input("Enter your number: "))
    b = int(input("Enter your number: "))

    sum = (a+b)  
    print("Sum : ",sum)

## Function Call
# avg()
# print("Thank you!")
# add()

##2.'Quick Quiz' Using three methods and print your name . 
## Method 1
def user():
    name = input("Enter your good name: ")
    print(f"Have a good day {name}")

# user()
# print("Thank you!")

## Method 2
def user1(name, ending):
    print("Good day,",name)
    print(ending) 

# user1("Crime","Thank you!")

## Method 3
def user2(name, ending):
    print("Good day,",name)
    print(ending) 
    return "Done"

# a = user2("Crime","Thank you!")
# print(a)

##3.DEFAULT ARGUMENT 
def goodday(name,endin = "Thank you!"):
    print(f"Good Day {name}")
    print(endin)

# goodday("Crime")


##4.DEFAULT PARMETER VALUE 
def greet(name = "Stranger"):
    print(name)

# greet()
# greet("Crime")

##5.RECURSION FUNCTION
def factorial(n):
    if (n == 1 or n == 0):
        return 1
    return n * factorial(n - 1)

# n = int(input("Enter your number: ")) 

# print(f"Factorial of {n} is: {factorial(n)}")

##6.Create a function that prints "Hello World".
def hee():
    print("Hello World")

# hee()

##Create a function that takes a name and prints Hello, Name.
def take(name):
    print(f"Hello {name}")

# take("Crime")

##Create a function that returns the sum of two numbers.
def num():
    a = 5
    b = 6
    print(a + b)

# num()

##Create a function that returns the largest of two numbers.
def numbers():
    a = 55
    b = 7
    if (a > b):
        print(f"largest number is: {a}")
    elif (b > a):
        print(f"largest number is: {b}")

# numbers()

##Create a function to check whether a number is even or odd.
def check():
    n1 = int(input("Enter a number: "))

    if (n1 %2 == 0):
        print("Even")
    elif (n1 %2 != 0):
        print("Odd")

# check()

##Create a function that returns the square of a number.
def sq():
    n = int(input("Enter a number: "))
    square = n*n
    print(square)

# sq()

##Create a function that counts the number of vowels in a string.
def co():
    n = "education"
    vowel = "aeiou"
    count = 0

    for char in n:
        if char in vowel:
            count += 1

    print(count)

# co()

##Create a function that finds the factorial of a number using a function.
def factorial(n):
    fact = 1

    for i in range(1,1+n):
        fact *= i

    return fact

# print(factorial(6))

##Create a function that returns the reverse of a string.
def rev():
   reverse = ""
   for char in reversed("ihsnaM yb emirC"):
       reverse += char
       
   return reverse
  
# print(rev())      
       
##Create a function that checks whether a number is prime.
def number(n):
    for i in range(2 , n):

        if (n % i == 0):
            print("Not prime")
            break
    else:
        print("Prime")

# number(9)

##Recursion Questions
##Find the factorial of a number using recursion.
def factorial(n):
    if (n == 1 or n == 0):
        return 1
    return n * factorial(n-1)

# print(factorial(5))

##Find the sum of first n natural numbers using recursion.
def natural(n):
    if (n == 1 or n == 0):
        return 1
    return n + natural(n - 1)

# print(natural(7)) ## 1+2+3+4+5+6+7 = 28

##Print numbers from 1 to n using recursion.
def number(n):

    if (n == 0):
        return
    
    number(n - 1)
    print(n)

# n = int(input("Enter a number: "))
# number(n)

##Print numbers from n to 1 using recursion.
def number1(n):
    if (n == 0):
        return

    print(n)
    number1(n - 1)

# n = int(input("Enter a number:" ))
# number1(n)

##Find the nth Fibonacci number using recursion.
def nth_n_number(n):
    if(n == 0):
        return 0
    
    elif (n == 1):
        return 1
    
    ## print(n)
    return nth_n_number(n - 1) + nth_n_number(n - 2)

# n = int(input("Enter number n: "))
# print(nth_n_number(n))

##Find the power of a number (a^b) using recursion.
def number(a,b):
    if (b == 0):
        return 1

    return a * number(a, b- 1)

# n1 = int(input("Enter n1:  "))
# n2 = int(input("Enter n2:  "))

# print(number(n1,n2))

##Count the digits in a number using recursion.
def greet(n):
    if (n == 0):
        return 0

    return 1 + greet(n // 10)

# n = int(input("Enter a number: "))
# print(greet(n))

##Find the sum of digits of a number using recursion.?
def add(n):
    if (n == 0):
        return 0
    
    return (n % 10) + add(n // 10)

# n = int(input("Enter your numbers: "))
# print(add(n))

##Reverse a string using recursion.
def rev(s):
    if (s == ""):
        return ""

    return rev(s[1:]) + s[0]

# s = input("Enter string: ")
# print(rev(s))

##Check whether a string is a palindrome using recursion.
def palindrome(s):
    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return palindrome(s[1:-1])

# s = input("Enter your str: ")
# print(palindrome(s))

##Challenge Questions
##Find the maximum element in a list using recursion.
def find_max(listt):
    if len(listt) == 1:
        return listt[0]

    max_rest = find_max(listt[1:])

    if listt[0] > max_rest:
        return listt[0]
    else:
        return max_rest

# my_list = [12,3,4,56,777]
# print(find_max(my_list))

##Find the minimum element in a list using recursion.
def find_min(listt):
    if len(listt) == 1:
        return listt[0]

    min_rest = find_min(listt[1:])

    if listt[0] < min_rest:
        return listt[0]
    else:
        return min_rest

# my_list = [12,233,34,7]
# print(find_min(my_list))

##Calculate the product of all elements in a list using recursion.
def product(lst):
    if len(lst) == 1:
        return lst[0]

    return lst[0] * product(lst[1:])

# my_list = [1,2,3,4]
# print(product(my_list))

##Count occurrences of a character in a string using recursion.
def count_char(ch,s):
    if len(s) == 0:
        return 0

    return (1 if s[0] == ch else 0) + count_char (ch,s[1:])

s = "banana"
ch = "a"
# print(f"your string {s} , your character {ch}")
# print(count_char(ch , s))

##Convert a decimal number to binary using recursion.
def decimal_to_binary(n):
    if n == 0:
        return ""

    return decimal_to_binary(n // 2)+ str(n % 2)

n = 7
print(decimal_to_binary(n)) 