#!/usr/bin/env python
# -*- coding: utf8 -*-

import Test as test


"""
┌───┬───┬───┐
│ 1 │ 2 │ 3 │
├───┼───┼───┤
│ 4 │ 5 │ 6 │
├───┼───┼───┤
│ 7 │ 8 │ 9 │
└───┼───┼───┘
    │ 0 │
    └───┘
"""


def neighbours(c):
	if c == '0':
		return ['8', '0']
	if c == '1':
		return ['1', '2', '4']
	if c == '2':
		return ['1', '2', '3', '5']
	if c == '3':
		return ['2', '3', '6']
	if c == '4':
		return ['1', '4', '5', '7']
	if c == '5':
		return ['2', '4', '5', '6', '8']
	if c == '6':
		return ['3', '5', '6', '9']
	if c == '7':
		return ['4', '7', '8']
	if c == '8':
		return ['5', '7', '8', '9', '0']
	if c == '9':
		return ['6', '8', '9']


def add_digits(observed, current_digits):
	if not observed:
		return current_digits
	digits = []
	for c in neighbours(observed[0]):
		for cd in current_digits:
			digits.append(cd + c)
	return add_digits(observed[1:], digits)


def get_pins(observed):
	if not observed:
		return
	current_digits = neighbours(observed[0])
	digits = add_digits(observed[1:], current_digits)
	return digits


def test_unit():
	test.describe('example tests')
	expectations = [('8', ['5', '7', '8', '9', '0']),
		('11', ["11", "22", "44", "12", "21", "14", "41", "24", "42"]),
		('369', ["339", "366", "399", "658", "636", "258", "268", "669", "668", "266", "369", "398", "256", "296", "259", "368", "638", "396", "238", "356", "659", "639", "666", "359", "336", "299", "338", "696", "269", "358", "656", "698", "699", "298", "236", "239"])]

	for tup in expectations:
		test.assert_equals(sorted(get_pins(tup[0])), sorted(tup[1]), 'PIN: ' + tup[0])


test_unit()
