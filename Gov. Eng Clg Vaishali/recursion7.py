def rev( s, si, li ):

    if( si>li ):
        return
        
    s[si], s[li] = s[li], s[si]
    
    rev( s, si+1, li-1 )



s = list("hello")

rev( s, 0, len(s)-1 )

print( "".join(s) )