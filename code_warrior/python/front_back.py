#!/usr/bin/env python3
# -*- coding: utf8 -*-

import Test as test

class Node(object):
	def __init__(self, data=None):
		self.data = data
		self.next = None


def front_back_split(source, front, back):
	if source is None:
		raise ValueError('source is None!')
	if front is None:
		raise ValueError('source is None!')
	if back is None:
		raise ValueError('source is None!')
	if len(source) < 2:
		raise ValueError('source contains too little items!')


test.it("should be able to handle all None arguments.")
test.expect_error("throw an error if source, front, and back lists are None.", lambda : front_back_split(None, None, None))

test.it("should be able to handle cases where one argument is None.")
test.expect_error("error should be thrown if source is None.", lambda : front_back_split(None, Node(), Node()))
test.expect_error("error should be thrown if front is None.", lambda : front_back_split(Node(), None, Node()))
test.expect_error("error should be thrown if back is None.", lambda : front_back_split(Node(), None, Node()))

test.it("should be able to handle a list of length 0 (empty list) or 1")
test.expect_error("error should be thrown if source has an empty node.", lambda : front_back_split(Node(), Node(), Node()))
test.expect_error("error should be thrown if source has only one node.", lambda : front_back_split(Node(23), Node(), Node()))

test.it("should be able to handle a list of length 2.")
source = build_one_two()
front, back = Node(), Node()
front_back_split(source, front, back)
assert_linked_list_equals(front, Node(1), "front should be 1 -> None.")
assert_linked_list_equals(back, Node(2), "back should be 2 -> None.")

test.it("should be able to handle a list of length 3")
source = build_one_two_three()
front, back = Node(), Node()
front_back_split(source, front, back)
assert_linked_list_equals(front, build_list([1, 2]), "front should be 1 -> 2 -> None.")
assert_linked_list_equals(back, build_list([3]), "back should be 3 -> None.")

test.it("should be able to handle a list of length 6")
source = build_one_two_three_four_five_six()
front, back = Node(), Node()
front_back_split(source, front, back)
assert_linked_list_equals(front, build_list([1, 2, 3]), "front should be 1 -> 2 -> 3 -> None.")
assert_linked_list_equals(back, build_list([4, 5, 6]), "back should be 4 -> 5 ->6 -> None.")

test.it("should be able to handle a list of length 11")
source = build_list([3, 4, 6, 1, 2, 4, 2, 0, 3, 2, 6])
front, back = Node(), Node()
front_back_split(source, front, back)
assert_linked_list_equals(front, build_list([3, 4, 6, 1, 2, 4]), "front should be 3 -> 4 -> 6 -> 1 -> 2 -> 4 -> None.")
assert_linked_list_equals(back, build_list([2, 0, 3, 2, 6]), "back should be 2 -> 0 -> 3 -> 2 -> 6 -> None.")

test.it("should be able to handle a list of length 16")
source = build_list([3, 4, 6, 1, 2, 4, 2, 0, 3, 2, 6, 6, 5, 1, 2, 9])
front, back = Node(), Node()
front_back_split(source, front, back)
assert_linked_list_equals(front, build_list([3, 4, 6, 1, 2, 4, 2, 0]), "front should be 3 -> 4 -> 6 -> 1 -> 2 -> 4 -> 2 -> 0 -> None.")
assert_linked_list_equals(back, build_list([3, 2, 6, 6, 5, 1, 2, 9]), "back should be 2 -> 0 -> 3 -> 2 -> 6 -> 6 -> 5 -> 1 -> 2 -> 9 -> None.")
