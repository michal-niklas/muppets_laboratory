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



def push(head, data):
	new_node = Node(data)
	new_node.next = head
	return new_node


def build_nodes(arr):
	head = Node(arr[0])
	n = head
	for d in arr[1:]:
		nn = Node(d)
		n.next = nn
		n = nn
	return head

def build_one_two_three():
	return build_nodes([1, 2, 3])


def build_one_two():
	return build_nodes([1, 2])

def build_two_one():
	return build_nodes([2, 1])

def build_three_two_one():
	return build_nodes([3, 2, 1])

def build_four_five_six():
	return build_nodes([4, 5, 6])

def build_one_two_three_four_five_six():
	return build_nodes([1, 2, 3, 4, 5, 6])

def build_four_five_six_one_two_three():
	return build_nodes([4, 5, 6, 1, 2, 3, ])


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


def insert_sort(head):
	if head is None:
		return None
	nn = None
	h = head
	while h is not None:
		nn = sorted_insert(nn, h.data)
		h = h.next
	if nn is None:
		nn = head
	return nn


def append(listA, listB):
	if listA is None:
		return listB
	if listB is None:
		return listA
	ra = listA
	rb = listB
	while ra.next is not None:
		ra = ra.next
	ra.next = listB
	return listA


def assert_linked_list_equals(listA, listB, txt):
	return test.assert_linked_list_equals(listA, listB, txt)


test.it("should be able to handle two empty lists.")
test.assert_equals(append(None, None), None, "appending two empty lists should return None.")

test.it("should be able to handle one empty list and one non-empty list.")
assert_linked_list_equals(append(None, build_one_two_three()), build_one_two_three(), "appending a list to None should return the list.")
assert_linked_list_equals(append(build_one_two_three(), None), build_one_two_three(), "appending None to a list should return the list.")

test.it("should be able to handle two non-empty lists of length 1.")
assert_linked_list_equals(append(Node(1), Node(2)), build_one_two(), "appending a list to another list should return the concatenated list.")
assert_linked_list_equals(append(Node(2), Node(1)), build_two_one(), "appending a list to another list should return the concatenated list.")
assert_linked_list_equals(append(Node(2), Node(1)).next.next, None, "None should exist at end of concatenated linked list.")

test.it("should be able to handle two non-empty lists of length > 1.")
assert_linked_list_equals(append(build_one_two_three(), build_four_five_six()), build_one_two_three_four_five_six(), "appending a list to another list should return the concatenated list.")
assert_linked_list_equals(append(build_four_five_six(), build_one_two_three()), build_four_five_six_one_two_three(), "appending a list to another list should return the concatenated list.")
assert_linked_list_equals(append(build_four_five_six(), build_one_two_three()).next.next.next.next.next.next, None, "None should exist at end of concatenated linked list.")

