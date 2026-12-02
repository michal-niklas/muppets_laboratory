import Test

def show(xx):
	s = []
	for x in xx:
		s.append("%d" % (ord(x)))
	#print(eval("def greet():\n\treturn ''.join([chr(c) for c in [%s]])\n\ngreet()" % (', '.join(s))))
	print(eval("''.join([chr(c) for c in [%s]])" % (', '.join(s))))

def greet():
    return ''.join([chr(c) for c in [104, 101, 108, 108, 111, 32, 119, 111, 114, 108, 100, 33]])

    
    
def main():
	show('hello world!')
	Test.assert_equals(greet(), 'hello world!')
	

main()
