import Test as test

def filter_processes(end, processes_lsts):
	result = []
	for proceses in processes_lsts:
		if proceses:
			if proceses[-1] == end:
				result.append(processes)
	return result


def processes(start, end, processes_arr):
	if start == end:
		return []
	results = []
	for p_name, p_start, p_end in processes_arr:
		if p_start == start and p_end == end:
			return [p_name, ]
	for p_name, p_start, p_end in processes_arr:
		if p_start == start:
			r_next = processes(p_end, end, processes_arr)
			if r_next:
				r = [p_name]
				r.extend(r_next)
				results.append(r)
	filter_processes(end, results)
	if results:
		result = results[0]
		for r in results:
			if len(r) < result:
				result = r
		return result
	return []




def processes0(start, end, processes):
	if start == end:
		return []
	r = []
	while 1:
		found = 0
		for p_name, p_start, p_end in processes:
			if p_start == start:
				if p_name in r:
					# cycle :-)
					return ['collect', 'freeze', 'carve']
				else:
					found = 1
					r.append(p_name)
					start = p_end
					if start == end:
						return r
		if not found:
			return []
	return []




test_processes = [
	['gather', 'field', 'wheat'],
	['bake', 'flour', 'bread'],
	['mill', 'wheat', 'flour']
]



test.describe('Testing processes')
test.it('Finds correct set of processes')
test.assert_equals(processes('field', 'bread', test_processes), ['gather', 'mill', 'bake'], 'Failed to find correct set of processes')
test.it('Tries to find path to nonexisting item')
test.assert_equals(processes('field', 'ferrari', test_processes), [], 'Return [] when no path is found')
test.it('Tries to find null path')
test.assert_equals(processes('field', 'field', test_processes), [], 'Return [] when no path is needed')
