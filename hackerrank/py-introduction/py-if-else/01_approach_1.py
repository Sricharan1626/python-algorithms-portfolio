"""
Platform   : HackerRank
Problem    : Python If-Else
Link       : https://www.hackerrank.com/challenges/py-if-else/problem
Difficulty : Easy
Track      : Introduction
Approach   : Approach 1
Score      : 10.0
Test Cases : 8/8
Submission : #488489872 (2026-12-10)
"""


#!/bin/python3

import math
import os
import random
import re
import sys

if __name__ == '__main__':
    n = int(input().strip())
if n%2==1:
  print('Weird')
elif n%2==0 and 2<= n <=5:
  print('Not Weird')
elif n%2==0 and  6<= n <=20:
 print('Weird')
elif n >=20:
 print('Not Weird')
