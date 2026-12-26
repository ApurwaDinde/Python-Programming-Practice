# Problem : 
# Write a Python program that takes an integer as input and determines whether the number is Weird or Not Weird based on the given conditions.
# Conditions:
# - If the number is odd, print Weird.
# - If the number is even and between 2 and 5 (inclusive), print Not Weird.
# - If the number is even and between 6 and 20 (inclusive), print Weird.
# - If the number is even and greater than 20, print Not Weird.
# Problem Link :
# https://www.hackerrank.com/challenges/py-if-else/problem?isFullScreen=true

# Solution :
n = int(input())

if n % 2 != 0:
    print("Weird")
    
elif n >= 2 and n <= 5:
    print("Not Weird")
    
elif n >=6 and n <=20:
    print("Weird")
else:
    print("Not Weird")
