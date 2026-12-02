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


def insert_nth(head, index, data):
	nn = Node(data)
	if head is None:
		return nn
	if index < 0:
		raise ValueError('invalid index!')
	elif index == 0:
		nn.next = head
		head = nn
	else:
		r = head
		for _ in range(index - 1):
			r = r.next
			if r is None:
				raise ValueError('invalid index!')
		nn.next = r.next
		r.next = nn
	return head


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


test.it("should be able to handle an empty list.")
test.assert_equals(insert_nth(None, 0, 12).data, 12, "should be able to insert a node on an empty/None list.")
test.assert_equals(insert_nth(None, 0, 12).next, None, "value at index 1 should be None.")

test.it("should be able to insert a new node at the head of a list.")
test.assert_equals(insert_nth(build_one_two_three(), 0, 23).data, 23, "should be able to insert new node at head of list.")
test.assert_equals(insert_nth(build_one_two_three(), 0, 23).next.data, 1, "value for node at index 1 should be 1.")
test.assert_equals(insert_nth(build_one_two_three(), 0, 23).next.next.data, 2, "value for node at index 2 should be 2.")
test.assert_equals(insert_nth(build_one_two_three(), 0, 23).next.next.next.data, 3, "value for node at index 3 should be 3.")
test.assert_equals(insert_nth(build_one_two_three(), 0, 23).next.next.next.next, None, "value at index 4 should be None.")

test.it("should be able to insert a new node at index 1 of a list.")
test.assert_equals(insert_nth(build_one_two_three(), 1, 23).data, 1, "value for node at index 0 should be 1.")
test.assert_equals(insert_nth(build_one_two_three(), 1, 23).next.data, 23, "value for node at index 1 should be 23")
test.assert_equals(insert_nth(build_one_two_three(), 1, 23).next.next.data, 2, "value for node at index 2 should be 2.")
test.assert_equals(insert_nth(build_one_two_three(), 1, 23).next.next.next.data, 3, "value for node at index 3 should be 3.")
test.assert_equals(insert_nth(build_one_two_three(), 1, 23).next.next.next.next, None, "value at index 4 should be None.")

test.it("should be able to insert a new node at index 2 of a list.")
test.assert_equals(insert_nth(build_one_two_three(), 2, 23).data, 1, "head should remain unchanged after inserting new node at index 2")
test.assert_equals(insert_nth(build_one_two_three(), 2, 23).next.data, 2, "value at index 1 should remain unchanged after inserting new node at index 2")
test.assert_equals(insert_nth(build_one_two_three(), 2, 23).next.next.data, 23, "value for node at index 2 should be 23.")
test.assert_equals(insert_nth(build_one_two_three(), 2, 23).next.next.next.data, 3, "value for node at index 3 should be 3.")
test.assert_equals(insert_nth(build_one_two_three(), 2, 23).next.next.next.next, None, "value at index 4 should be None.")

test.it("should be able to insert a new node at tail of a list.")
test.assert_equals(insert_nth(build_one_two_three(), 3, 23).data, 1, "head should remain unchanged after inserting new node at tail")
test.assert_equals(insert_nth(build_one_two_three(), 3, 23).next.data, 2, "value at index 1 should remain unchanged after inserting new node at tail")
test.assert_equals(insert_nth(build_one_two_three(), 3, 23).next.next.data, 3, "value for node at index 2 should be 3.")
test.assert_equals(insert_nth(build_one_two_three(), 3, 23).next.next.next.data, 23, "value for node at index 3 should be 23.")
test.assert_equals(insert_nth(build_one_two_three(), 3, 23).next.next.next.next, None, "value at index 4 should be None.")

test.it("should raise exception if index is too large.")
test.expect_error("Invalid index value should raise error.", lambda : insert_nth(build_one_two_three(), 4, 23))
