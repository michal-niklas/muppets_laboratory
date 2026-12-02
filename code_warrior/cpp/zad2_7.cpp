#include <iostream>
#include <vector>
#include <iterator>
#include <algorithm>

using namespace std;

enum class TypRosliny { Owoc, Warzywo };

struct Roslina {
	TypRosliny typ;
	std::string nazwa;
};

// Później, przygotowała sobie koszyk jako implementację zbioru:
using Koszyk = std::vector<Roslina>;

std::ostream& operator<<(std::ostream &out, const Roslina &roslina)
	{
	if (roslina.typ == TypRosliny::Owoc)
		cout << "t:owoc";
	if (roslina.typ == TypRosliny::Warzywo)
		cout << "t:warzywo";
	cout << " n=";
	cout << roslina.nazwa;
	return out;
	}

std::ostream& operator<<(std::ostream &out, const Koszyk &koszyk)
	{
	cout << "rzeczy w koszyku: " << koszyk.size() << endl;
	int i = 0;
	for (Roslina r: koszyk)
		out << ++i << " " << r << endl;
	return out;
	}


bool is_it_pear_fun(Roslina roslina)
	{
	return roslina.nazwa == "gruszka";
	}


bool czy_jest_gruszka_fun(const Koszyk &koszyk)
	{
	return std::find_if(koszyk.begin(), koszyk.end(), is_it_pear_fun) != std::end(koszyk);
	}


bool czy_jest_gruszka_lambda(const Koszyk &koszyk)
	{
	auto is_it_pear = [](Roslina r){ return r.nazwa == "gruszka"; };
	return std::find_if(koszyk.begin(), koszyk.end(), is_it_pear) != std::end(koszyk);
	}


bool czy_jest_gruszka(const Koszyk &koszyk)
	{
	return czy_jest_gruszka_fun(koszyk) && czy_jest_gruszka_lambda(koszyk);
	}


bool czy_same_owoce(const Koszyk &koszyk)
	{
	return std::all_of(koszyk.begin(), koszyk.end(), [](const Roslina &roslina) { return roslina.typ == TypRosliny::Owoc; } );
	}

bool czy_same_warzywa(const Koszyk &koszyk)
	{
	return std::all_of(koszyk.begin(), koszyk.end(), [](const Roslina &roslina){ return roslina.typ == TypRosliny::Warzywo; } );
	}


bool czy_jest_jakis_owoc(const Koszyk &koszyk)
	{
	return std::any_of(koszyk.begin(), koszyk.end(), [](const Roslina &roslina){ return roslina.typ == TypRosliny::Owoc; } );
	}


bool czy_jest_jakies_warzywo(const Koszyk &koszyk)
	{
	return std::any_of(koszyk.begin(), koszyk.end(), [](const Roslina &roslina){ return roslina.typ == TypRosliny::Warzywo; } );
	}


bool zadnego_owocu(const Koszyk &koszyk)
	{
	return std::none_of(koszyk.begin(), koszyk.end(), [](const Roslina &roslina){ return roslina.typ == TypRosliny::Owoc; } );
	}


bool zadnego_warzywa(const Koszyk &koszyk)
	{
	return std::none_of(koszyk.begin(), koszyk.end(), [](const Roslina &roslina){ return roslina.typ == TypRosliny::Warzywo; } );
	}


int zlicz_owoce(const Koszyk &koszyk)
	{
	return std::count_if(koszyk.begin(), koszyk.end(), [](const Roslina &roslina) { return roslina.typ == TypRosliny::Owoc; } );
	}


int zlicz_warzywa(const Koszyk &koszyk)
	{
	return std::count_if(koszyk.begin(), koszyk.end(), [](const Roslina &roslina) { return roslina.typ == TypRosliny::Warzywo; } );
	}


  struct DivisibleBy
    {
        const int d;
        DivisibleBy(int n) : d(n) {}
        bool operator()(int n) const { return n % d == 0; }
    };

struct StartsWith
	{
	const char c;
	StartsWith(char litera) : c(litera) {}
	bool operator()(Roslina r) const { return r.nazwa.length() > 0 && r.nazwa[0] == c; }
	};


bool operator<(const Roslina &r1, const Roslina &r2)
	{
	return r1.nazwa < r2.nazwa;
	}


bool OwoceFirst(const Roslina &r1, const Roslina &r2)
	{
	if (r1.typ == TypRosliny::Owoc && r2.typ == TypRosliny::Warzywo)
		return true;
	return r1.nazwa < r2.nazwa;
	}


bool StartsWith_b(Roslina r)
	{
	return (r.nazwa.length() > 0 && (r.nazwa[0] == 'b' || r.nazwa[0] == 'B'));
	}

void usun_zaczynajace_sie_od_b(Koszyk &koszyk)
	{
	auto iter = std::remove_if(koszyk.begin(), koszyk.end(), StartsWith_b);
	koszyk.erase(iter);
	}


void usun_zaczynajace_sie_od(Koszyk &koszyk, char litera)
	{
	auto iter = std::remove_if(koszyk.begin(), koszyk.end(), StartsWith('b'));
	koszyk.erase(iter);
	}


void zadanie8(Koszyk &koszyk)
	{
	cout << endl << "*** zad 8 *** " << endl;
	cout << koszyk << endl;
	}


void zadanie9(Koszyk &koszyk)
	{
	cout << endl << "*** zad 9 *** " << endl;
	cout << "czy jest gruszka: " << czy_jest_gruszka(koszyk) << endl;
	}


void zadanie10(Koszyk &koszyk)
	{
	cout << endl << "*** zad 10 *** " << endl;
	cout << "czy same owoce: " << czy_same_owoce(koszyk) << endl;
	cout << "czy same warzywa: " << czy_same_warzywa(koszyk) << endl;
	cout << "jakis owoc: " << czy_jest_jakis_owoc(koszyk) << endl;
	cout << "jakies warzywo: " << czy_jest_jakies_warzywo(koszyk) << endl;
	cout << "zadnego owocu: " << zadnego_owocu(koszyk) << endl;
	cout << "zadnego warzywa: " << zadnego_warzywa(koszyk) << endl;
	}


void zadanie11(Koszyk &koszyk)
	{
	cout << endl << "*** zad 11 *** " << endl;
	cout << "Liczba owocow: " << zlicz_owoce(koszyk) << endl;
	cout << "Liczba warzyw: " << zlicz_warzywa(koszyk) << endl;
	}


void zadanie12(Koszyk &koszyk)
	{
	cout << endl << "*** zad 12 *** " << endl;
	cout << koszyk << endl;
	char letter = 'b';
	cout << "usuwanie roslin na litere '"<<letter<<"' ..." << endl;
//	koszyk.erase(std::remove_if(koszyk.begin(), koszyk.end(), StartsWith_b), koszyk.end());
	koszyk.erase(std::remove_if(koszyk.begin(), koszyk.end(), StartsWith(letter)), koszyk.end());
	cout << koszyk << endl;
	}


void zadanie13(Koszyk &koszyk)
	{
	cout << endl << "*** zad 13 *** " << endl;
	for (size_t i = 0; i < koszyk.size() - 1; i++)
		cout << "czy " << koszyk[i] << " < " << koszyk[i + 1] << ": " << (koszyk[i] < koszyk[i + 1]) << endl;
	}



void zadanie14(Koszyk &koszyk, Koszyk &koszyk_marty)
	{
	cout << "sortowanie..." << endl;
	sort(koszyk.begin(), koszyk.end(), OwoceFirst);
	sort(koszyk_marty.begin(), koszyk_marty.end(), OwoceFirst);

	sort(koszyk_marty.begin(), koszyk_marty.end(), OwoceFirst);


	cout << "koszyk Malgosi:" << endl << koszyk << endl;
	cout << "koszyk Marty:" << endl << koszyk_marty << endl;


	Koszyk koszyk_wspolny;
	std::set_intersection(koszyk.begin(), koszyk.end(), koszyk_marty.begin(), koszyk_marty.end(), std::back_inserter(koszyk_wspolny));
	cout << "rzeczy wpolne:" << endl << koszyk_wspolny << endl;

	Koszyk koszyk_rozny_malgosi;
	Koszyk koszyk_rozny_marty;
	std::set_difference(koszyk.begin(), koszyk.end(), koszyk_marty.begin(), koszyk_marty.end(), std::inserter(koszyk_rozny_malgosi, koszyk_rozny_malgosi.end()));
	std::set_difference(koszyk_marty.begin(), koszyk_marty.end(), koszyk.begin(), koszyk.end(), std::inserter(koszyk_rozny_marty, koszyk_rozny_marty.end()));
	cout << "rzeczy tylko u Malgosi:" << endl << koszyk_rozny_malgosi << endl;
	cout << "rzeczy tylko u Marty:" << endl << koszyk_rozny_marty << endl;
	}


void zadanie15(Koszyk &koszyk, Koszyk &koszyk_marty)
	{
	cout << endl << "*** zad 15 *** " << endl;
	Koszyk wspolny;
	std::set_union(koszyk.begin(), koszyk.end(), koszyk_marty.begin(), koszyk_marty.end(), std::back_inserter(wspolny));
	cout << "koszyk wspolny:" << endl << wspolny << endl;
	}


void zadanie_od_7_do_15()
	{
	//oraz utworzyła swój wymarzony kolorowy koszyk:
	Koszyk koszyk;

	Roslina jablko;
	jablko.typ = TypRosliny::Owoc;
	jablko.nazwa = "jablko";
	koszyk.push_back(jablko);

	Roslina gruszka;
	gruszka.typ = TypRosliny::Owoc;
	gruszka.nazwa = "gruszka";
	koszyk.push_back(gruszka);

	Roslina sliwka;
	sliwka.typ = TypRosliny::Owoc;
	sliwka.nazwa = "sliwka";
	koszyk.push_back(sliwka);

	Roslina burak;
	burak.typ = TypRosliny::Warzywo;
	burak.nazwa = "burak";
	koszyk.push_back(burak);

	Roslina banan;
	banan.typ = TypRosliny::Owoc;
	banan.nazwa = "banan";
	koszyk.push_back(banan);

	Roslina morela;
	morela.typ = TypRosliny::Owoc;
	morela.nazwa = "morela";
	koszyk.push_back(morela);

	Roslina ogorek;
	ogorek.typ = TypRosliny::Warzywo;
	ogorek.nazwa = "ogorek";
	koszyk.push_back(ogorek);

	Roslina pomidor;
	pomidor.typ = TypRosliny::Warzywo;
	pomidor.nazwa = "pomidor";
	koszyk.push_back(pomidor);


	zadanie8(koszyk);
	zadanie9(koszyk);
	zadanie10(koszyk);
	zadanie11(koszyk);
	zadanie12(koszyk);
	zadanie13(koszyk);


	cout << endl << "*** zad 14 *** " << endl;
	Koszyk koszyk_marty;
	koszyk_marty.push_back(jablko);
	koszyk_marty.push_back(gruszka);
	koszyk_marty.push_back(sliwka);
	koszyk_marty.push_back(burak);
	koszyk_marty.push_back(banan);

	Roslina rzodkiewka;
	rzodkiewka.typ = TypRosliny::Warzywo;
	rzodkiewka.nazwa = "rzodkiewka";
	koszyk_marty.push_back(rzodkiewka);

	zadanie14(koszyk, koszyk_marty);
	zadanie15(koszyk, koszyk_marty);
	}


int main()
	{
	zadanie_od_7_do_15();
	return 0;
	}
