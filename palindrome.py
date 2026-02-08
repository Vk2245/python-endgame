# s = input("enter the word:")
# flag = True

# for i in range(0,len(s)//2):
#     if s[i] != s[len(s)-1-i]:
#         flag = False
#         print("not a palindrome")
#         break

# if flag:
#     print("palindrome")


#=======================================
#alternative

# s = input("enter the word: ")

# if s == s[::-1]:
#     print("palindrome")
# else:
#     print("not a palindrome")


#===================================

def palindrom (n):
    num = n
    result = 0
    
    while num>0:
        ld=num%10
        result= result*10+ld
        num=num//10
    return n==result

print (palindrom(1221))