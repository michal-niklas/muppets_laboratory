#include <iostream>
#include <string>
using namespace std;

bool isPalindrom(const std::string& str)
{
	int sl = str.length();
	int m = sl / 2;
	for (int i = 0; i < m; ++i)
		{
		char ch1 = str[i];
		char ch2 = str[sl - i - 1];
		if (tolower(ch1) != tolower(ch2))
			return false;
		}
	return true;
}

void test(const std::string& str)
	{
		cout << str << "=" << isPalindrom(str) << endl;
	}

int main()
{
	test("a");
	test("ab");
	test("abc");
	test("aba");
	test("abA");
	return 0;
}
