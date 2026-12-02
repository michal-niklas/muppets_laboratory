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

def build_list(arr):
	return build_nodes(arr)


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


def remove_duplicates(head):
	if head is None:
		return head
	datas = {}
	h = head
	while h.next is not None:
		datas[h.data] = 1
		if h.next.data in datas.keys():
			h.next = h.next.next
		else:
			h = h.next
	return head


def assert_linked_list_equals(listA, listB, txt):
	return test.assert_linked_list_equals(listA, listB, txt)


test.it("should be able to handle an empty list.")
test.assert_equals(remove_duplicates(None), None, "removing duplicates from None should return None.")

test.it("should be able to handle a list of length 1.")
test.assert_equals(remove_duplicates(Node(23)).data, 23, "removing duplicates from linked list consisting of one node should return the node.")

test.it("should be able to handle a list without duplicates.")
assert_linked_list_equals(remove_duplicates(build_one_two_three()), build_one_two_three(), "removing duplicates from a linked list without duplicates node should return the list.")
assert_linked_list_equals(remove_duplicates(build_one_two_three_four_five_six()), build_one_two_three_four_five_six(), "removing duplicates from linked list without duplicates node should return the list.")

test.it("should be able to handle a list with duplicates.")
assert_linked_list_equals(remove_duplicates(build_list([1, 2, 2])), build_list([1, 2]), "should remove the duplicate '2' entries")
assert_linked_list_equals(remove_duplicates(build_list([1, 1, 1, 1, 1])), build_list([1]), "should remove the duplicate '1' entries")
assert_linked_list_equals(remove_duplicates(build_list([1, 2, 3, 3, 4, 4, 5])), build_list([1, 2, 3, 4, 5]), "should remove the duplicate '3' and '4' entries")
assert_linked_list_equals(remove_duplicates(build_list([1, 1, 1, 1, 2, 2, 2, 2])), build_list([1, 2]), "should remove the duplicate '1' and '2' entries")
