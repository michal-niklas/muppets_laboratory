#include <iostream>
#include <fstream>
#include <regex>

using namespace std;

void read_whole_file(const char *fn, string &text)
	{
	ifstream input_file(fn);
	if (input_file.is_open())
		{
		std::stringstream str_stream;
		str_stream << input_file.rdbuf();
		text = str_stream.str();
		}
	else
		cerr << "brak pliku: [" << fn << "]\n";
	}


void print_phones(string& text)
	{
	//std::regex phones_regex("(\\d{2}-\\d{2}-\\d{2}-\\d{3})|(\\d{2} \\d{2} \\d{2} \\d{3})|(\\d{2} \\d{3} \\d{2} \\d{2})|(\\d{3}-\\d{2}-\\d{2}-\\d{2})|(0048\\d{9})|(\\+48\\d{9})|(\\+48 \\d{3}-\\d{2}-\\d{2}-\\d{2})|(\\(0\\d{2}\\) \\d{7})");
	//std::regex phones_regex(R"(\d{2}-\d{2}-\d{2}-\d{3})|(\d{2} \d{2} \d{2} \d{3})|(\d{2} \d{3} \d{2} \d{2})|(\d{3}-\d{2}-\d{2}-\d{2})|(0048\d{9})|(\+48\d{9})|(\+48 \d{3}-\d{2}-\d{2}-\d{2})|(\(\d{3}\) \d{7})");

	//std::regex phones_regex( "(\\d{2}-\\d{2}-\\d{2}-\\d{3})|(\\d{2} \\d{2} \\d{2} \\d{3})|(\\d{2} \\d{3} \\d{2} \\d{2})|(\\d{3}-\\d{2}-\\d{2}-\\d{2})|(0048\\d{9})|(\\+48\\d{9})|(\\+48 \\d{3}-\\d{2}-\\d{2}-\\d{2})|(\\(\\d{3}\\) \\d{7})");
	std::regex phones_regex("(\\d{2}-\\d{2}-\\d{2}-\\d{3})|(\\d{2} \\d{2} \\d{2} \\d{3})|(\\d{2} \\d{3} \\d{2} \\d{2})|(\\d{3}-\\d{2}-\\d{2}-\\d{2})|(0048\\d{9})|(\\+48\\d{9})|(\\+48 \\d{3}-\\d{2}-\\d{2}-\\d{2})|(\\(\\d{3}\\) \\d{7})");


	auto phones_begin = std::sregex_iterator(text.begin(), text.end(), phones_regex);
	auto phones_end = std::sregex_iterator();

	std::cout << "Found " << std::distance(phones_begin, phones_end) << " words:\n";

	for (std::sregex_iterator i = phones_begin; i != phones_end; ++i)
		{
		std::smatch match = *i;                                                 
		std::string match_str = match.str(); 
		std::cout << match_str << '\n';
		}
	}


int main()
	{
	string text;
	read_whole_file("numery_tel.txt", text);
	print_phones(text);
	}
