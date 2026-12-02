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


def sorted_insert(head, data):
	nn = Node(data)
	if head is None:
		return nn
	if head.data > data:
		nn.next = head
		return nn
	n = head
	while n.next is not None:
		if n.next.data > data:
			break
		n = n.next
	nn.next = n.next
	n.next = nn
	return head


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
test.assert_equals(sorted_insert(None, 23).data, 23, "should be able to insert a node on an empty/None list.")
test.assert_equals(sorted_insert(None, 23).next, None, "value at index 1 should be None.")

test.it("should be able to insert a new node at the head of a list.")
test.assert_equals(sorted_insert(build_one_two_three(), 0.5).data, 0.5, "should be able to insert new node at head of list.")
test.assert_equals(sorted_insert(build_one_two_three(), 0.5).next.data, 1, "value for node at index 1 should be 1.")
test.assert_equals(sorted_insert(build_one_two_three(), 0.5).next.next.data, 2, "value for node at index 2 should be 2.")
test.assert_equals(sorted_insert(build_one_two_three(), 0.5).next.next.next.data, 3, "value for node at index 3 should be 3.")
test.assert_equals(sorted_insert(build_one_two_three(), 0.5).next.next.next.next, None, "value at index 4 should be None.")

test.it("should be able to insert a new node at index 1 of a list.")
test.assert_equals(sorted_insert(build_one_two_three(), 1.5).data, 1, "value for node at index 0 should be 1.")
test.assert_equals(sorted_insert(build_one_two_three(), 1.5).next.data, 1.5, "value for node at index 1 should be 1.5")
test.assert_equals(sorted_insert(build_one_two_three(), 1.5).next.next.data, 2, "value for node at index 2 should be 2.")
test.assert_equals(sorted_insert(build_one_two_three(), 1.5).next.next.next.data, 3, "value for node at index 3 should be 3.")
test.assert_equals(sorted_insert(build_one_two_three(), 1.5).next.next.next.next, None, "value at index 4 should be None.")

test.it("should be able to insert a new node at index 2 of a list.")
test.assert_equals(sorted_insert(build_one_two_three(), 2.5).data, 1, "head should remain unchanged after inserting new node at index 2")
test.assert_equals(sorted_insert(build_one_two_three(), 2.5).next.data, 2, "value at index 1 should remain unchanged after inserting new node at index 2")
test.assert_equals(sorted_insert(build_one_two_three(), 2.5).next.next.data, 2.5, "value for node at index 2 should be 2.5.")
test.assert_equals(sorted_insert(build_one_two_three(), 2.5).next.next.next.data, 3, "value for node at index 3 should be 3.")
test.assert_equals(sorted_insert(build_one_two_three(), 2.5).next.next.next.next, None, "value at index 4 should be None.")

test.it("should be able to insert a new node at tail of a list.")
test.assert_equals(sorted_insert(build_one_two_three(), 3.5).data, 1, "head should remain unchanged after inserting new node at tail")
test.assert_equals(sorted_insert(build_one_two_three(), 3.5).next.data, 2, "value at index 1 should remain unchanged after inserting new node at tail")
test.assert_equals(sorted_insert(build_one_two_three(), 3.5).next.next.data, 3, "value for node at index 2 should be 3.")
test.assert_equals(sorted_insert(build_one_two_three(), 3.5).next.next.next.data, 3.5, "value for node at index 3 should be 3.5.")
test.assert_equals(sorted_insert(build_one_two_three(), 3.5).next.next.next.next, None, "value at index 4 should be None.")
