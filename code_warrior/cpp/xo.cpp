#include <iostream>
#include <sstream>

using namespace std;


bool XO(const std::string& str)
{
	int cnt_x = 0;
	int cnt_o = 0;
	for (int i = 0; i < str.length(); ++i)
		{
		char c = str[i];
		if (c == 'x' || c == 'X')
			++cnt_x;
		else if (c == 'O' || c == 'o')
			++cnt_o;
		}
	return cnt_x == cnt_o;
}


bool test_XO(const string& a, bool expected)
{
	bool r = XO(a);
    cout << "XO(" << a << ")\t";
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
	test_XO("ooxx", true);
	test_XO("xooxx", false);
	test_XO("ooxXm", true);
	test_XO("zpzpzpp", true);
	test_XO("zzoo", false);
}
