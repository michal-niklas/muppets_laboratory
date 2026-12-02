#!/usr/bin/env python3
# -*- coding: utf8 -*-

import Test as test

def is_eq(criteria):
	sc = str(criteria)
	if len(sc) > 1:
		if sc[0] in '<>':
			return 0
	return 1

eq_fun = lambda(x, y): x == y
neq_fun = lambda(x, y): x != y
gtheq_fun = lambda(x, y): x >= y
gth_fun = lambda(x, y): x > y
lesseq_fun = lambda(x, y): x <= y
less_fun = lambda(x, y): x < y


def excel_eval(v, criteria):
	s = str(v) + criteria
	s = s.replace('<>', '!=')
	#print(s)
	return eval(s)


def get_arr(values, criteria):
	if is_eq(criteria):
		arr = [x for x in values if x == criteria]
	else:
		arr = [x for x in values if excel_eval(x, criteria)]
	#print(arr)
	return arr


def count_if(values, criteria):
	return len(get_arr(values, criteria))


def sum_if(values, criteria):
	return sum(get_arr(values, criteria))


def average_if(values, criteria):
	arr = get_arr(values, criteria)
	return float(sum(arr)) / len(arr)


test.describe('count_if tests')
test.it('Criteria is exact match')
test.assert_equals(count_if([1,3,5,3],3),2)
test.assert_equals(count_if(['John','Steve','Rachel','Rebecca','John','John'],'John'),3)

test.it('Criteria is ">="')
test.assert_equals(count_if([1,3,5,3],'>=3'),3)

test.it('Criteria is "<="')
test.assert_equals(count_if([1.5,3,5,3,0,-1,-5],'<=1.5'),4)

test.it('Criteria is ">"')
test.assert_equals(count_if([1,3,5,3.5],'>3'),2)

test.it('Criteria is "<"')
test.assert_equals(count_if([1,3,5,3,0,-1,-5],'<1'),3)

test.it('Criteria is "<>"')
test.assert_equals(count_if([1,3,5,3,0,-1,-5],'<>1'),6)


test.describe('sum_if tests')
test.it('Criteria is exact match')
test.assert_equals(sum_if([1,3,5,3],3),6)

test.it('Criteria is ">="')
test.assert_equals(sum_if([1,3,5,3],'>=3'),11)

test.it('Criteria is "<="')
test.assert_equals(sum_if([1.5,3,5,3,0,-1,-5],'<=1.5'),-4.5)

test.it('Criteria is ">"')
test.assert_equals(sum_if([1,3,5,3.5],'>3'),8.5)

test.it('Criteria is "<"')
test.assert_equals(sum_if([1,3,5,3,0,-1,-5],'<1'),-6)

test.it('Criteria is "<>"')
test.assert_equals(sum_if([1,3,5,3,0,-1,-5],'<>1'),5)


test.describe ('average_if tests')
test.it('Criteria is exact match')
test.assert_equals(average_if([1,3,5,3],3),3)

test.it('Criteria is ">="')
test.assert_equals(average_if([1,3,5,3],'>=3'),11/3.0)

test.it('Criteria is "<="')
test.assert_equals(average_if([1.5,3,5,3,0,-1,-5],'<=1.5'),-1.125)

test.it('Criteria is ">"')
test.assert_equals(average_if([1,3,5,3.5],'>3'),4.25)

test.it('Criteria is "<"')
test.assert_equals(average_if([1,3,5,3,0,-1,-5],'<1'),-2)

test.it('Criteria is "<>"')
test.assert_equals(average_if([1,3,5,3,0,-1,-5],'<>1'),5/6.0)
