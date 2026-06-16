

# Take string as userinput and store words of the string in dictionary with there length


s = input("Enter string: ")

li = s.split()

dic = { }

for i in li:
    dic[i] = len(i)
    
   
print( dic )
