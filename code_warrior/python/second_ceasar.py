#!/usr/bin/env python3
# -*- coding: utf8 -*-

import Test as test

import math

LETTERS_L = 'abcdefghijklmnopqrstuvwxyz'
LETTERS_U = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def divide_str(s, part_len_arr):
	result = []
	start = 0
	for l in part_len_arr:
		result.append(s[start:start + l])
		start += l
	return result


def divide_str_for_runners(s, runners_cnt):
	ls = len(s)
	if ls % runners_cnt == 0:
		part_len_arr = [math.floor(ls / runners_cnt) for _ in range(runners_cnt)]
	else:
		part_len = math.floor(ls / runners_cnt) + 1
		part_len_arr = [part_len for _ in range(runners_cnt - 1)]
		rest = ls - sum(part_len_arr)
		if rest:
			part_len_arr.append(rest)
	#print('ls: %s;     runners: %d     arr: %s' % (ls, runners_cnt, part_len_arr))
	return divide_str(s, part_len_arr)


def rotate_char(c, shift):
	idx = LETTERS_L.find(c)
	if idx >= 0:
		return LETTERS_L[(idx + shift) % len(LETTERS_L)]
	idx = LETTERS_U.find(c)
	if idx >= 0:
		return LETTERS_U[(idx + shift) % len(LETTERS_U)]
	return c


def encode_str(strng, shift):
	print('encoding(%s, %d)' % (strng, shift))
	result = []
	if strng:
		first_ch = strng[0].lower()
		second_ch = rotate_char(first_ch, shift)
		result.append(first_ch)
		result.append(second_ch)
		for c in strng:
			result.append(rotate_char(c, shift))
	resul_str = ''.join(result)
	return divide_str_for_runners(resul_str, 5)


def decode(arr):
	print('decoding(%s)' % (arr))
	result = []
	txt = ''.join(arr)
	if len(txt) > 2:
		shift = ord(txt[1]) - ord(txt[0])
		for c in txt[2:]:
			result.append(rotate_char(c, -shift))
	return ''.join(result)


def make_test(txt, shift, expected):
	coded = encode_str(txt, shift)
	test.assert_equals(coded, expected)
	decoded = decode(coded)
	test.assert_equals(txt, decoded)

make_test("I should have known that you would have a perfect answer for me!!!", 1, ["ijJ tipvme ibw", "f lopxo uibu z", "pv xpvme ibwf ", "b qfsgfdu botx", "fs gps nf!!!"])
make_test("O CAPTAIN! my Captain! our fearful trip is done;", 1, ["opP DBQUBJ", "O! nz Dbqu", "bjo! pvs g", "fbsgvm usj", "q jt epof;"])
make_test("abcdefghjuty12", 1, ['abbc', 'defg', 'hikv', 'uz12'])
