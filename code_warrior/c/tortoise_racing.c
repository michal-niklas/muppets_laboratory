#include <stdio.h>
#include <stdlib.h>

int round_int(double n)
	{
	return (int)n;
	}


void secs_to_hms(int s0, int *result)
	{
	int h = 0;
	int m = 0;
	int s = s0;
	if (s > 59)
		{
		m = s / 60;
		s = s % 60;
		}
	if (m > 59)
		{
		h = m / 60;
		m = m % 60;
		}
	result[0] = h;
	result[1] = m;
	result[2] = s;
	}


int* race(int v1, int v2, int g)
	{
	int* result = calloc(3, sizeof(int));
	result[0] = -1;
	result[1] = -1;
	result[2] = -1;
	if (v1 >= v2)
		return result;
	int s = round_int(3600.0  * g / (v2 - v1));
	secs_to_hms(s, result);
	return result;
	}


int main()
	{
	int* r = race(720, 850, 70);
	printf("%d %d %d", r[0], r[1], r[2]);
	return 0;
	}
