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

test.describe("tests for counting the length of a linked list.")
list = build_one_two_three()
test.assert_equals(length(None), 0, "Length of null list should be zero.")
test.assert_equals(length(Node(99)), 1, "Length of single node list should be one.")
test.assert_equals(length(list), 3, "Length of the three node list should be three.")

test.describe("tests for counting occurrences of a particular integer in a linked list.")
list = build_one_two_three();
test.assert_equals(count(list, 1), 1, "list should only contain one 1.")
test.assert_equals(count(list, 2), 1, "list should only contain one 2.")
test.assert_equals(count(list, 3), 1, "list should only contain one 3.")
test.assert_equals(count(list, 99), 0, "list should return zero for integer not found in list.")
test.assert_equals(count(None, 1), 0, "null list should always return count of zero.")
