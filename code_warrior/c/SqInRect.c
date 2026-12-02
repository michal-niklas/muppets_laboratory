#include <stdlib.h>


// C returns a structure named Data.
// array is the returned array.
// sz is array size. 
// If from the beginning square length == square width
// return a Data with sz = 0.
typedef struct Data Data;
struct Data {
     int *array;
     int sz;
};

Data* sqInRect(int lng, int wdth) {
	Data *result = calloc(1, sizeof(Data));
	int i;
	result->array = calloc(lng, sizeof(int));
	result->sz = 0;
	if (lng == wdth)
		return result;
	while (1)
		{
		if (lng == wdth)
			{
			result->array[result->sz++] = lng;
			break;
			}
		if (lng < wdth)
			{
			result->array[result->sz++] = lng;
			wdth -= lng;
			}
		if (wdth < lng)
			{
			result->array[result->sz++] = wdth;
			lng -= wdth;
			}
		if (wdth == 1)
			{
			for (i = 0; i < lng; ++i)
				result->array[result->sz++] = 1;
			break;
			}
		if (lng == 1)
			{
			for (i = 0; i < wdth; ++i)
				result->array[result->sz++] = 1;
			break;
			}
		}
	return result;
	}
