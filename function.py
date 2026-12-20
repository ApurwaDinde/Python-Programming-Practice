# Problem: Write a Function
# Problem Link: 
# https://www.hackerrank.com/challenges/write-a-function/problem?isFullScreen=true
# Description: 
# This program determines whether a given year is a leap year according to the Gregorian calendar rules.
# A leap year contains 366 days instead of 365, with an additional day (February 29).
# #Example:
# Input:
# 1990

# Output:
# False

# Explanation:
# 1990 is not divisible by 4, so it is not a leap year.


def is_leap(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False
year = int(input())
