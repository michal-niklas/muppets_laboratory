#!/usr/bin/env python3
# -*- coding: utf8 -*-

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


def push(head, data):
	# Your code goes here.
	new_node = Node(data)
	new_node.next = head
	return new_node


def build_one_two_three():
	chained = None
	chained = push(chained, 3)
	chained = push(chained, 2)
	chained = push(chained, 1)
	return chained


test.describe("tests for inserting a node before another node.")
test.assert_equals(push(None, 1).data, 1, "Should be able to create a new linked list with push().")
test.assert_equals(push(None, 1).next, None, "Should be able to create a new linked list with push().")
test.assert_equals(push(Node(1), 2).data, 2, "Should be able to prepend a node to an existing node.")
test.assert_equals(push(Node(1), 2).next.data, 1, "Should be able to prepend a node to an existing node.")

test.describe("tests for building a linked list.")
build_one_two_three()
test.assert_equals(build_one_two_three().data, 1, "First node should should have 1 as data.")
test.assert_equals(build_one_two_three().next.data, 2, "First node should should have 1 as data.")
test.assert_equals(build_one_two_three().next.next.data, 3, "Second node should should have 2 as data.")
test.assert_equals(build_one_two_three().next.next.next, None, "Third node should should have 3 as data.")
