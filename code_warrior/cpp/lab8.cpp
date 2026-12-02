#include <iostream>

using namespace std;


class element
{
protected:
    int prad;
    int napiecie;
public:
    string nazwa;
    element()
    {
        nazwa = "element";
        napiecie = 0;
        prad = 0;
    };
	virtual ~element() { }
    virtual void wymuszenie(int arg_prad = 0, int arg_napiecie = 0) {};
    friend int obwod(element* arg1, element* arg2);
    virtual string daj_nazwe() { return nazwa;}
};

class rezystor :public element
{
protected:
    int rezystancja;
public:
    rezystor(int R)
    {
        nazwa = "rezystor";
        rezystancja = R;
    }
    virtual string daj_nazwe() { return nazwa + " r=" + to_string(rezystancja);}
    virtual void wymuszenie(int arg_prad=0, int arg_napiecie=0)
    {
        prad=arg_prad;
        napiecie= arg_napiecie;
        cout << endl <<  "Jestem elementem klasy REZYSTOR" << endl;
        cout << " Mam U = " << napiecie << " oraz I = " << prad << " rezystancja=" << rezystancja << endl;
    }
};

class cewka :public element
{
protected:
    int indukcyjnosc;
public:
    cewka(int B)
    {
        nazwa = "cewka";
        indukcyjnosc = B;
    }
    virtual string daj_nazwe() { return nazwa + " i=" + to_string(indukcyjnosc);}
    virtual void wymuszenie(int arg_prad=0, int arg_napiecie=0)
    {
        prad=arg_prad;
        napiecie= arg_napiecie;
        cout << endl <<  "Jestem elementem klasy CEWKA" << endl;
        cout << " Mam U = " << napiecie << " oraz I = " << prad << " indukcyjnosc=" << indukcyjnosc << endl;
    }
    };

class kondensator :public element
{
protected:
    int pojemnosc;
public:
    kondensator(int P)
    {
        nazwa = "kondensator";
        pojemnosc = P;
    }
    virtual string daj_nazwe() { return nazwa + " p=" + to_string(pojemnosc);}
    virtual void wymuszenie(int arg_prad=0, int arg_napiecie=0)
    {
        prad=arg_prad;
        napiecie= arg_napiecie;
        cout << endl << "Jestem elementem klasy KONDENSATOR" << endl;
        cout << " Mam U = " << napiecie << " oraz I = " << prad << " pojemnosc=" << pojemnosc << endl;
    }
};


int obwod(element* arg1, element* arg2)
{
    if(arg1->napiecie == arg2->napiecie && arg1->prad==arg2->prad)
        return 3;
    if(arg1->prad==arg2->prad)
        return 1;
    if(arg1->napiecie == arg2->napiecie)
        return 2;
    return 0;
}


int main()
{
    element* tab[5];
    tab[0] = new cewka(1);
    tab[1] = new kondensator(2);
    tab[2] = new rezystor(5);
    tab[3] = new kondensator(2);
    tab[4] = new cewka(10);

    tab[0]->wymuszenie(5,10);
    tab[1]->wymuszenie(3,10);
    tab[2]->wymuszenie(3,10);
    tab[3]->wymuszenie(5,1);
    tab[4]->wymuszenie(2,2);

	cout << endl << endl << "sprawdzanie obwodow:" << endl;

    for(int i=0; i<5; i++)
    {
        for(int j=i; j<5; j++)
        {
           switch(obwod(tab[i],tab[j]))
                {
                case 1:
                {
                    cout << "element "<< tab[i]->daj_nazwe() <<" jest polaczony szeregowo z elementem "<< tab[j]->daj_nazwe()  <<endl;break;
                }
                case 2:
                {
                    cout << "element "<< tab[i]->daj_nazwe() <<" jest polaczony rownolegle z elementem "<<tab[j]->daj_nazwe() <<endl;break;
                }
                case 3:
                {
                    cout << "element "<< tab[i]->daj_nazwe() <<" polaczony rownolegle i szeregowo z elementem " << tab[j]->daj_nazwe() <<endl;break;
                }
                }
        }
    }
    for(int i=0; i<5; i++)
    {
        delete tab[i];
    }
    return 0;
}




