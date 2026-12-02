#include <iostream>
#include <sstream>
#include <cmath>

using namespace std;


class Arge
{
  public:
  static int nbYear(int p0, double percent, int aug, int p);
};


int Arge::nbYear(int p0, double percent, int aug, int p) {
	int r = 0;
	int population = p0;
	double pc = percent / 100.0;
	while (population < p) {
		++r;
		population += population * pc + aug;
	}
	return r;
}
	

bool dotest(int p0, double percent, int aug, int p, int expected)
{
	int r = Arge::nbYear(p0, percent, aug, p);
    cout << "nbYear(" << p0 << ")\t";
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
	dotest(1500, 5, 100, 5000,15);
	dotest(1500000, 2.5, 10000, 2000000, 10);
	dotest(1500000, 0.25, 1000, 2000000, 94);
	dotest(1500000, 0.25, -1000, 2000000, 151);
	return 0;
}
