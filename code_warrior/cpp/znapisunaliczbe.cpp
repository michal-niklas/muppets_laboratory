#include <iostream>
#include <sstream>

using namespace std;


string sum_str(const string& a, const string& b)
{
    int ai = stoi(a);
    int bi = stoi(b);
    return to_string(ai + bi);
}

bool test_sum(const string& a, const string& b,string expected)
{
    string r = sum_str(a, b);
    cout << "sum_str(" << a << ", " << b << ")\t";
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
//    cout << test_sum("987", "", "987");
    //cout << test_sum("", "", "0");
    cout << test_sum("6", "4","10");
}
