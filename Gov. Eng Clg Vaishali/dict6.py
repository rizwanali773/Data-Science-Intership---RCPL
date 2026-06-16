

# Take string as user-input and store words of the string in dictionary with there length
# Take string as user-input and store words of the string in dictionary with there frequency of the each word


s = input("Enter string: ")

li = s.split()

dic = { }

for i in li:
    dic[i] = li.count(i)
    
   
print( dic )
