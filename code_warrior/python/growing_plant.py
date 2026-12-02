from math import ceil

def growing_plant1(up_speed, down_speed, desired_height):
	day = 1
	height = 0
	while 1:
		height += up_speed
		if height >= desired_height:
			break
		height -= down_speed
		day += 1
	return day


def growing_plant2(up_speed, down_speed, desired_height):
	#return max([ceil((desired_height-up_speed)/(up_speed-down_speed)),0])+1
	return max([ceil((desired_height-up_speed) / (up_speed-down_speed)), 0]) + 1
	# select id, 1 + (select max(x) from unnest(ARRAY[(ceil((desired_height-up_speed)::float / (up_speed-down_speed))), 0]) x)::int as num_days from growing_plant;




def test_growing_plant(up_speed, down_speed, desired_height):
	print('\n\n---')
	print(up_speed, down_speed, desired_height)
	r1 = growing_plant1(up_speed, down_speed, desired_height)
	r2 = growing_plant2(up_speed, down_speed, desired_height)
	if r1 == r2:
		print('ok: %d' % (r1))
	else:
		print('ERROR: %s != %s' % (r1, r2))
	#print('diff %s' % (r2 - r1))
	#print('%s' % (desired_height / up_speed))
	#print('%s' % (desired_height / down_speed))


test_growing_plant(100, 10, 910)
test_growing_plant(10, 9, 4)
test_growing_plant(5, 2, 5)
test_growing_plant(5, 2, 6)

test_growing_plant(52, 50, 304)
