'''
li = [12, -5, 8, -1, 20, 0]
print number that are multiple of 6.

print number which is greater than the average.
'''

li = [12, -5, 8, -1, 20, 0]

for i in li: print(i, end=" ") if(i%6 == 0 and i>0) else None

print()

for i in li: print(i, end=" ") if( i> (sum(li)/len(li)) ) else None