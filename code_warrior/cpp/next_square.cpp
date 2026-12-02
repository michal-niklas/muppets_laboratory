#include <iostream>
#include <sstream>
#include <cmath>

using namespace std;

long int findNextSquare(long int sq) {
	// Return the next square if sq if a perfect square, -1 otherwise
	double r = sqrt(sq);
	if (ceil(r) != floor(r))
		return -1;
	long int n2 = ceil(r) + 1;
	return n2 * n2;
}



bool test_findNextSquare(long int n, long int expected)
{
	long int r = findNextSquare(n);
    cout << "findNextSquare(" << n << ")\t";
    if (r == expected)
    {
        cout << "ok\n";
        return true;
    }
    cout << "ERROR r="<< r << "; expected="<< expected << "\n";
    return false;
}

int main()
{
        test_findNextSquare(121, 144);
        test_findNextSquare(625, 676);
        test_findNextSquare(319225, 320356);
        test_findNextSquare(15241383936, 15241630849);
        test_findNextSquare(155, -1);
}
