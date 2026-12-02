#include <string>
#include <iostream>

using namespace std;

const string VOVELS = "aeiou";
const string CODES = "12345";


char encode_letter(char c, const std::string &str_from, const std::string &str_to)
  {
  size_t p = str_from.find(c);
  if (p == string::npos)
    return c;
  return str_to[p];
  }


std::string exchange_letters(const std::string &str, const std::string &str_from, const std::string &str_to) {
  string result = "";
  for (size_t i = 0; i < str.length(); ++i)
	result += encode_letter(str[i], str_from, str_to);
  return result;
}



std::string encode(const std::string &str) {
  return exchange_letters(str, VOVELS, CODES);
}

std::string decode(const std::string &str) {
  return exchange_letters(str, CODES, VOVELS);
}



bool test_encode(const std::string &str, const std::string &expected)
{
	string r = encode(str);
	cout << "test_encode(" << str << ")\t";
	if (r == expected)
	{
		cout << "ok\n";
		return true;
	}
	cout << "ERROR r="<< r << "; expected="<< expected << "\n";
	return false;
}


bool test_decode(const std::string &str, const std::string &expected)
{
	string r = decode(str);
	cout << "test_encode(" << str << ")\t";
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
    test_encode("hello","h2ll4");
    test_encode("How are you today?","H4w 1r2 y45 t4d1y?");
    test_encode("This is an encoding test.","Th3s 3s 1n 2nc4d3ng t2st.");
    
    test_decode("h2ll4","hello");
    test_decode("H4w 1r2 y45 t4d1y?","How are you today?");
    test_decode("Th3s 3s 1n 2nc4d3ng t2st.","This is an encoding test.");
}
