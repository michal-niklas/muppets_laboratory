// https://jug.put.poznan.pl/lab-psio/Lab%2002%20-%20Algorytmy.html

#include <algorithm>
#include <string>
#include <iostream>

using namespace std;


template<typename T>

void print_vector(std::vector<T> &v) {
	for (const auto &item : v)
		cout << item << ", ";
	cout << endl;
}



std::vector<size_t> find_all2(const string& input, char c)
{
	std::vector<size_t> result;
	for (size_t i = 0; i < input.length(); ++i)
		if (input[i] == c)
			result.push_back(i);
	return result;
}


std::vector<size_t> find_all(const string& input, char c)
{
	std::vector<size_t> result;
	int start = 0;
	while (true) {
		size_t n = input.find(c, start);
		if (n == string::npos)
			break;
		result.push_back(n);
		start += n + 1;
	}
	return result;
}



std::vector<string> split_m(const string& input, char c=' ')
{
	std::vector<string> result;
	string w = "";
	for (size_t i = 0; i < input.length(); ++i)
		{
		if (input[i] == c)
			{
			if (w.length() > 0)
				result.push_back(w);
			w = "";
			}
		else
			w += input[i];
		}
	if (w.length() > 0)
		result.push_back(w);
	return result;
}


vector<string> split(const string& zdanie,char znak = ' ')
{
    size_t start = 0;
    vector<string> a;
    string wyraz;
    for (size_t i = 0; i < zdanie.length(); ++i)
      {
      if (zdanie[i] == znak)
         {
          wyraz = zdanie.substr(start, i - start);
		cout << "w=[" << wyraz << "]" << endl;
          a.push_back(wyraz);
          start = i + 1;
         }
     }
     wyraz = zdanie.substr(start);
     cout << "wk=[" << wyraz << "]" << endl;
     a.push_back(wyraz);
    return a;
}

string find_longest_word(const string& input)
{
	std::vector<string> r = split(input, ' ');
	string result = "";
	if (r.size() > 0)
		for (const auto &item : r)
			if (item.length() > result.length())
				result = item;
	return result;
}


string find_and_replace(const string &input, const string & from, const string &to)
	{
	string result = input;
	size_t p = input.find(from);
	if (p != string::npos)
		{
		result = "";
		size_t start = 0;
		while (p != string::npos)
			{
			result += input.substr(start, p);
			result += to;
			start = p + from.length();
			p = input.find(from, start);
			}
		result += input.substr(start);
		}
	return result;
	}


void babelki(vector<double> &data)
{
	int max_step = data.size() - 1;
	double tmp;
	while (true)
		{
		int changes = 0;
		for (int i = 0; i < max_step; ++i)
			{
			if (data[i] > data[i + 1])
				{
				++changes;
				tmp = data[i];
				data[i] = data[i + 1];
				data[i + 1] = tmp;
				}
			}
		--max_step;
		if (changes == 0)
			return;
		}
}


#include <filesystem>
#include <iostream>

void print_cwd()
	{
	std::filesystem::path cwd = std::filesystem::current_path();
	cout << "current dir: " << cwd << endl;
	}

vector<double> sortowanie_babelkowe(vector<double> &a)
{

    int rozmiar = a.size();
    bool is_changed;

    do {
        is_changed = false;
        for(int i = 0; i < rozmiar-1 ; i++)
        {
            if(a[i]>a[i+1])
            {
				cout << "zamiana"<<endl;
                double tmp = a[i];
                a[i] = a[i+1];
                a[i+1] = tmp;
                is_changed = true;
                print_vector(a);
            }
        }
    } while(is_changed);
	cout << "b()\n";
    return a;
}


int binary_search(vector<int> &data, int needle)
{
	int result = -1;
	int start_idx = 0;
	int end_idx = data.size() - 1;
	//cout << "bs("<<needle<<")\n";
	while (true)
		{
		if (start_idx > end_idx)
			return -1;
		int mdl = (start_idx + end_idx) / 2;
		//cout << start_idx << ":" << end_idx << ":" << mdl << endl;
		if (needle == data[mdl])
			return mdl;
		if (needle < data[mdl])
			end_idx = mdl - 1;
		else
			start_idx = mdl + 1;
		}
	return result;
}

void zad2()
{
	cout << "----\n--- zad 2 ---\n";
	std::string input = "Ala ma kota";
	std::vector<size_t> pos = find_all(input, 'a'); // wynik: {2, 5, 10}
	print_vector(pos);
	cout << "\n----------\n\n";
}

void zad3()
{
	cout << "----\n--- zad 3 ---\n";
	std::string input = "Ala ma kota kot jezdzi na Roombie";
	std::string longest = find_longest_word(input); // "Roombie"
	cout << longest;
	cout << "\n----------\n\n";
}
void zad4()
{
	cout << "----\n--- zad 4 ---\n";
	std::string sentence = "Ala ma kota";
	std::vector<std::string> words = split(sentence); // wynik: {"Ala", "ma", "kota"}
	print_vector(words);

	std::string csv = "Mount Everest,8848,1953";
	std::vector<std::string> data = split(csv, ','); // wynik: {"Mount Everest", "8848", "1953"}
	cout << "\n----------\n\n";
	print_vector(data);
}
void zad5()
{
	cout << "----\n--- zad 5 ---\n";
	std::string input = "Ala ma kota, kot zjadl Ale!";
	std::string output = find_and_replace(input, "kot", "hefalump"); // wynik: "Ala ma hefalumpa, hefalump zjadl Ale!"
	cout << output;
	cout << "\n----------\n\n";
}
void zad6()
{
	cout << "----\n--- zad 6 ---\n";
	vector<double> data {0.4, 2.5, 4.1, 1.1, 0.2};
	print_vector(data);
	//babelki(data);
	sortowanie_babelkowe(data);
	print_vector(data);
	cout << "\n----------\n\n";
}
void zad7()
{
	cout << "----\n--- zad 7 ---\n";
	vector<int> data {1, 2, 5, 8, 9, 11, 15};
	print_vector(data);
	int idx;
	for (int i = -1; i < 17; ++i)
		{
		idx = binary_search(data, i);
		cout << "idx(" << i << ")=" << idx << endl;
		}
	cout << "\n----------\n\n";
}
void zad8()
{
	cout << "----\n--- zad 8 ---\n";
	cout << "\n----------\n\n";
}
void zad9()
{
	cout << "----\n--- zad 9 ---\n";
	cout << "\n----------\n\n";
}
void zad10()
{
	cout << "----\n--- zad 10 ---\n";
	cout << "\n----------\n\n";
}


int main()
{
	print_cwd();
	zad2();
	zad3();
	zad4();
	zad5();
	zad6();
	zad7();
	zad8();
	zad9();
	zad10();
	return 0;
}
