/*
W  programie  głównym  utwórz  5 różnych  elementów (za  pomocą  tablicy 
wskaźników)  a  następnie  sprawdź  które  z podanych  elementów  mogą  być 
połączone  z  innymi  (sprawdź  wszystkie  kombinacje  w  pętlach).  Wyświetl  wyniki 
sprawdzenia w konsoli.
*/

#include <iostream>

using namespace std;

int MAX_TAB=5;

int main()
{
	int tab[5];
	for (int i = 0; i < MAX_TAB; ++i)
		tab[i] = i + 1;
	for (int i = 0; i < MAX_TAB; ++i)
		for (int j = i; j < MAX_TAB; ++j)
			cout << tab[i] << " jest polaczony szeregowo z elementem "<< tab[j] <<endl;
}
