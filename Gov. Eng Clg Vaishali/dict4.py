'''
WAP to store number with there square values inside dictionary.



dic = {}

for i in range(1, 11):
    dic[i] = i*i
    
    
print(dic)
'''

dic = { i:i*i for i in range(1, 11) }   
print(dic)


li = [ i*i for i in range(1, 11) ]  
print(li)