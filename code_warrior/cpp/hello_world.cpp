#include <stdio.h>


const char hw[] = {72, 101, 108, 108, 111, 44, 32, 87, 111, 114, 108, 100, 33};

const char *hello_world (void)
{
	return hw;
}


int main()
{
	printf(hello_world());
	return 0;
}
