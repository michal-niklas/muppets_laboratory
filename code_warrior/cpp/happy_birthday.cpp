#define MAX(a,b) (((a)>(b))?(a):(b))

int wrap(int height, int width, int length) {
	int m = MAX(heitht, width);
	m = MAX(m, length);
	return 20 + 2 * m + 2 * height + 2 * width + 2 * length;
}
