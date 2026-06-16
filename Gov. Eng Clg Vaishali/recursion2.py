# print n natural number in reverse order:

def fun( n ):

    if( n == 0 ):   # Base case
        return
        
    print( n, end=" ")
    fun(n-1)
    

fun(5)


