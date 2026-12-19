# Problem: Loops
# Problem Link: 
# https://www.hackerrank.com/challenges/python-loops/problem?isFullScreen=true
# Description: Read an integer n and use a for loop to iterate
# through all non-negative integers from 0 to n-1.
# Print the square of each number on a separate line.
# Example: Input = 5, Output = 0 1 4 9 16

n = int(input())
for i in range(n):
    print(i ** 2)
