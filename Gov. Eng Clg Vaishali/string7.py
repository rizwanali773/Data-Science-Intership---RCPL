'''
String functions:
(i). str.upper():   Converts all characters to uppercase.
(ii). str.lower():  Converts all characters to lowercase.
(iii). str.capitalize(): It just capitalize the first character.
(iv).   str.title(): Capitalized the first letter of each word.
(v).    str.strip(): Removes leading spaces.
(vi).  str.lstrip(): Removes leading spaces.
(vii). str.rstrip(): Removes leading spaces.
(viii). str.replace( old, new ): Replace occurences of a substring.
(ix). 

'''

text = "Hello World, I am developer: "
text2 = "  Hello     World        "

print( text.upper() )
print( text.lower() )
print( text.capitalize() )
print( text.title() ) 
print( text2.strip() ) 
print( text2.lstrip() )
print( text2.rstrip() ) 
print( text.replace( "developer", "engineer" ) )