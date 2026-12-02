#!/usr/bin/env python
# -*- coding: utf-8 -*-

def xmass_tree(height):
	space_cnt = height - 1
	star_cnt = 1
	for _ in range(height):
		spaces = ' ' * space_cnt
		stars = '*' * star_cnt
		print(spaces + stars)
		space_cnt -= 1
		star_cnt += 2


def main():
	height = 5
	xmass_tree(height)


if __name__ == '__main__':
	main()
