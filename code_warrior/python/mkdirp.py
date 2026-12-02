import Test as test

import os
import os.path


def mkdirp(*directories):
	"""Recursively create all directories as necessary"""
	dn = os.path.join(*directories)
	if not os.path.exists(dn):
		os.makedirs(dn)


mkdirp("/tmp", "directories", "can", "be", "made", "recursively")


test.expect(os.path.exists('/tmp/directories/can/be/made/recursively'), '/tmp/directories/can/be/made/recursively does not exist')
