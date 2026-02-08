# 1/1! + 2/2! + 3/3!..........

# fact =1

# result = 0

# n = int (input("enter the number :"))

# for i in range (n):
#     fact= fact*(i+1)
#     result= result + (i+1)/fact

# print(result)

#-----------------------------------------------------------

# *
# **
# ***
# ****

# n = int(input("enter the number of rows : "))
# for i in range (1,n+1):
#     j=0
#     while j <i:
#         print("*", end=" ")
#         j+=1
#     print()

# using for loops only

# n = int (input("enter the num of rows :"))
# for i in range (1,n+1):
#     for j in range (i):
#         print("*", end=" ")
#     print()

#===========================================================================
# 1
# 121
# 12321
# 1234321

# n = int(input("enter the num:"))

# for i in range(1,n+1):
#     for j in range (0,i):
#         j=j+1
#         print(j, end=" ")
#     for k in range (i-1,0,-1):
#         print(k, end =" ")
#     print()

#=======================================================================

# program to find prime nos between a given range

# low= int(input("enter the lower range :"))
# high = int (input("enter the upper range:"))
# prime=[]

# for i in range( low , high+1):
#     count =0
#     for j in range(1,i+1):
#         if(i%j==0):
#             count=count+1
#     if(count==2):
#         prime.append(i)
    

# print(prime)

#=============================================================================

#palindrome
s = input("enter the word:")


for i in range(0,len(s)//2):
    flag = True
    if s[i] != s[len(s)-1-i]:
        flag = False
        print("not a palindrome")
        break

    if flag:
        print("palindrome")