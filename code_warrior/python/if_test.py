def _if(bool_cond, func1, func2):
	if bool_cond:
		return func1()
	return func2()

def truthy(): print("True")
def falsey(): print("False")
_if(True, truthy, falsey)
# prints 'True' to the console
