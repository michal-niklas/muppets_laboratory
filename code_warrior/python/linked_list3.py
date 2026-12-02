#!/usr/bin/env python3
# -*- coding: utf8 -*-

# https://www.codewars.com/kata/55beec7dd347078289000021/solutions/python

import Test as test


class Node(object):
	def __init__(self, data):
		self.data = data
		self.next = None

	def __str__(self):
		result = []
		try:
			ptr = self
			while 1:
				if ptr is None:
					result.append('None')
					break
				result.append(str(ptr.data))
				ptr = ptr.next
		finally:
			return "->".join(result)


def length(node):
	l = 0
	n = node
	while n is not None:
		l += 1
		n = n.next
	return l


def count(node, data):
	c = 0
	n = node
	while n is not None:
		if n.data == data:
			c += 1
		n = n.next
	return c


def get_nth(node, index):
	if node is None:
		raise ValueError('node is None!')
	if index < 0:
		raise ValueError('invalid index!')
	r = node
	for _ in range(index):
		r = r.next
		if r is None:
			raise ValueError('invalid index!')
	return r


def push(head, data):
	new_node = Node(data)
	new_node.next = head
	return new_node


def build_one_two_three():
	chained = None
	chained = push(chained, 3)
	chained = push(chained, 2)
	chained = push(chained, 1)
	return chained


test.it("tests for getting the Nth node in a linked list.")
list = build_one_two_three()
test.assert_equals(get_nth(list, 0).data, 1, "First node should be located at index 0.")
test.assert_equals(get_nth(list, 1).data, 2, "Second node should be located at index 1.")
test.assert_equals(get_nth(list, 2).data, 3, "Third node should be located at index 2.")
test.expect_error("Invalid index value should throw error.", lambda : get_nth(list, 3))
test.expect_error("Invalid index value should throw error.", lambda : get_nth(list, -1))
test.expect_error("Invalid index value should throw error.", lambda : get_nth(list, 100))
test.expect_error("None linked list should throw error.", lambda : get_nth(None, 0))
