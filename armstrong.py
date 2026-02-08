from math import *

def armstrong(n):
    num =n 
    dig = int (log10(n)+1)
    result=0
    
    while num >0:
        ld = num%10
        result = result +ld**dig
        num =num//10
    return "yes its an armstrong number" if result==n else "not an armstrong number"
    
n = int(input("enter the number:"))
print(armstrong(n))