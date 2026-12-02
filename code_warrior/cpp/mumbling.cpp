#include <iostream>
#include <string>

using namespace std;

class Accumul
{
public:
	static string multiply_char(char c, int n)
		{
		string result = "";
		result += toupper(c);
		char cl = tolower(c);
		for (int i = 0; i < n; ++i)
			result += cl;
		return result;
		}

	static std::string accum(const std::string &s)
		{
		string result = "";
		for (unsigned int i = 0; i < s.length(); ++i)
			{
			if (i > 0)
				result += "-";
			result += multiply_char(s[i], i);
			}
		return result;
		}
};



bool test_accum(const std::string &str, const std::string &expected)
{
	string r = Accumul::accum(str);
    cout << "accum(" << str << ")\t";
    if (r == expected)
    {
        cout << "ok\n";
        return true;
    }
    cout << "ERROR r=\n"<< r << "\nexpected=\n"<< expected << "\n";
    return false;
}

int main()
	{
	test_accum("ZpglnRxqenU", "Z-Pp-Ggg-Llll-Nnnnn-Rrrrrr-Xxxxxxx-Qqqqqqqq-Eeeeeeeee-Nnnnnnnnnn-Uuuuuuuuuuu");
	test_accum("NyffsGeyylB", "N-Yy-Fff-Ffff-Sssss-Gggggg-Eeeeeee-Yyyyyyyy-Yyyyyyyyy-Llllllllll-Bbbbbbbbbbb");
	}
