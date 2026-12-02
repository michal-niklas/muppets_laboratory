import Test as test


#    Find a place as far from other people as possible
 #   Find a place as close to exit as possible


#Chairs 	1 	2 	3
#Patients 	1 	3 	2


#Chairs 	1 	2 	3	4
#Patients 	1 	3 	4	2

#Chairs 	1 	2 	3	4	5
#Patients 	1 	4 	3	5	2


#Chairs 	1 	2 	3	4	5	6
#Patients 	1 	5 	3	4	6	2


#Chairs 	1 	2 	3 	4 	5 	6 	7 	8 	9 	10
#Patients 	1 	7 	5 	8 	3 	9 	4 	6 	10 	2


#Chairs 	1 	2 	3 	4 	5 	6 	7 	8 	9
#Patients 	1 	7 	5 	8 	3 	9 	4 	6  	2







def last_chair(n):
    return n-1

    
test.assert_equals(last_chair(10), 9, 'Your solution failed the example test')
