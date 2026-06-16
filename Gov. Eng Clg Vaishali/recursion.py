
'''
Function:
	A function is a block of code that:
		Performs a specific tast
		Run only when you call
		Avoids code repetition
		
		
		def function_name( parameters ) -> return type:
			
			# Function body
			return value
            
    Recursive function:
        A function that calls itself is called recursive function:

'''

def greet(n):

    if n==0:     # Base Case
        return

    print(f"{n}. Hello ")
    greet(n-1)
    
    
greet(10)