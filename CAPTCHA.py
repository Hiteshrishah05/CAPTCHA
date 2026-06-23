import random #randomly selects the characters from the list
import math #imports math module to use floor function

captch=""#this stores the generated captcha

list=[1,2,3,4,5,6,7,8,9,'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']

for i in range(1,7): #this loop runs 6 times to generate a 6 character captcha
    c=math.floor(len(list)*random.random())
    captch=captch+str(list[c])  


print("CAPTCHA:",captch)