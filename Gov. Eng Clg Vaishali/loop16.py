'''
s = "programming"
print only vowels using an inline loop

'''

s = "programming"

for ch in s: print(ch, end=' ') if ch in "aeiou" else None
