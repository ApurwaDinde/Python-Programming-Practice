# Problem: Print Function
# Problem Link :
# https://www.hackerrank.com/challenges/python-print/problem?isFullScreen=true
# Description: Read an integer n and print all integers from 1 to n
# consecutively without spaces or using string methods.
# Example: Input = 3, Output = 123

n = int(input())
for i in range(1,n+1):
    print(i, end="")
