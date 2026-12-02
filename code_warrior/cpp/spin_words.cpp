#include <iostream>
#include <sstream>
#include <cmath>

using namespace std;

std::string spinWord(const std::string &str)
{
	if (str.length() < 5)
		return str;
	string result = "";
	for (int i = str.length()-1; i >= 0; --i)
		result += str[i];
	return result;
}


std::string spinWords(const std::string &str)
{
	if (str.length() < 5)
		return str;
	istringstream iss(str);
	string result = "";
	string s;
	int i = 0;
	while (getline(iss, s, ' ')) {
		if (++i > 1)
			result += ' ';
		result += spinWord(s);
	}
	return result;
} // spinWords


bool test_spinWords(const std::string &str, const std::string &expected)
{
	string r = spinWords(str);
    cout << "spinWords(" << str << ")\t";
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
	test_spinWords("Welcome", "emocleW");
	test_spinWords("to", "to");
	test_spinWords("CodeWars", "sraWedoC");
	test_spinWords("Hey fellow warriors", "Hey wollef sroirraw");
	test_spinWords("Burgers are my favorite fruit", "sregruB are my etirovaf tiurf");
	test_spinWords("Pizza is the best vegetable", "azziP is the best elbategev");
}
