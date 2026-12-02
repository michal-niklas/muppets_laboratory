def get_date(s):
	r = s
	if ' ' in s:
		arr = s.split(' ')
		r = arr[-1]
	return r


def remove_tags(s):
	result = []
	in_tag = 0
	for c in s:
		if c == '<':
			in_tag = 1
			continue
		if c == '>':
			in_tag = 0
			result.append(' ')
			continue
		if not in_tag:
			result.append(c)
	r = ''.join(result)
	while '  ' in r:
		r = r.replace('  ', ' ')
	return r.strip()


PAPAS_INFO = []

def get_int(s):
	try:
		return int(s)
	except:
		return -1


def add_papa_info(lst):
	if not lst:
		return
	"""
    Non è stato sepolto in una Basilica o Abbazia
    Non è nato a Roma, Impero o Stato pontificio
    Non ha iniziato il pontificato tra l'anno 1000 e l'anno 1800
    Il suo nome non contiene il "2 Nomi di Papa" di Karol W.
    Non è stato sepolto presso Catacombe o Grotte o Necropoli
    Non è il "Re degli Animali"
    Non si chiama Benedetto
    Non è "Clemente"
    Tra i papi con lo stesso nome nessuno è nato a Sulmona
    Non è morto in Febbraio
    Non appartiene al gruppo dei Papi Bonifacio
    Non ha terminato il pontificato tra il 100 e il 200 Dopo Cristo
    Non ha iniziato il pontificato prima del 100
    Non è un IV
    Non è sepolto a Firenze
    Non è il numero I
	
		He was not buried in a Basilica or Abbey
		He was not born in Rome, the Empire or the Papal State
		The pontificate has not begun between the year 1000 and the year 1800
    His name does not contain the "2 Names of Pope" used by Karol W.
		It was not buried at Catacombs or Caves or Necropolis
    Not the "King of the Animals"
		He is not called Benedict
		It is not "Clement"
    No one was born in Sulmona among the popes of the same name (Innocenty)
    He did not die in February
    It does not belong to the group of Popes Bonifacio
		He did not finish the pontificate between 100 and 200 After Christ
		He did not start the pontificate before 100
		It is not an IV
    He is not buried in Florence
		It is not the number I
	"""
	print(lst, len(lst))
	if len(lst) != 6:
		print('!!!\n\n\n')
	nome_pontificale = lst[0]
	#ritratto = lst[1]
	inizio_pontificato = lst[1]
	fine_pontificato = lst[2]
	nome_secolare = lst[3]
	luogo_di_nascita = lst[4]
	sepoltura = lst[5]
	#if nome_pontificale.endswith(" IV"):	return
	#if nome_pontificale.endswith(" I"):		return
	#if 'Benedetto' in nome_pontificale:		return
	#if 'Clemente' in nome_pontificale:		return
	# He did not finish the pontificate between 100 and 200 After Christ
	if fine_pontificato > 100 and fine_pontificato < 200:	return

	# He did not start the pontificate before 100
	#if inizio_pontificato < 100:		return

	#if 1000 < inizio_pontificato < 1800:		return
	# The pontificate has not begun between the year 1000 and the year 1800
	if inizio_pontificato > 1000 and inizio_pontificato < 1800:
		return

	if 'Roma' in luogo_di_nascita or 'Impero' in luogo_di_nascita or 'Stato Pontificio' in luogo_di_nascita:
		return
	if 'Basilica' in sepoltura or 'Abbazia' in sepoltura or 'Catacombe' in sepoltura or 'Grotte' in sepoltura or 'Necropoli' in sepoltura:
		return
	PAPAS_INFO.append(lst)

"""
['San  Silverio', '', '536', '537', '', 'Frosinone , Regno di Odoacre', 'Isola di  Palmarola ,  Ponza']
['Francesco', '', '2013', 'carica', 'Bergoglio', 'Buenos Aires ,     &#160;  Argentina', 'In vita']

N41 54.XXX+61 and E12 26.YYY+480

N41 54.597 E12 26.1017

XXX=110-61=    58
YYY=746-480=  266

---

N 41° 54.119 E 012° 26.746
I can give you only the coordinates, we solved this puzzle a long time ago, i don´ t remember the solution
Happy caching
fant
The spoiler image is in the checker!
Gratulation! Du hast es geschafft!
N 41 54.119 E 012 26.746
ist die richtige Lösung.
Zusatzinfo: Complimenti vivissimi !!!!! Sei veramente bravo/brava ad avere risolto l'enigma dei due PAPI ... Adesso ti aspetta un duro lavoro. Attenzione a non farti male.


Complimenti vivissimi !!!!! Sei veramente bravo/brava ad avere risolto l'enigma dei due PAPI ... Adesso ti aspetta un duro lavoro. Attenzione a non farti male.

---

My guess was good. The numbers XXX and YYY was simply sequentia number of pope. Thank you :-)



Hello,

I tried to guess pope from the quiz:
https://www.geocaching.com/geocache/GC7QB94_guess-who-are-my-popes

My solution is:
1. San Silverio
2. Francesco

Is it good guess?

Now I wanted to add some numbers to coordinates. My idea was to add years of pontificate, so I chosed San Dilvero who has 3 digit dates of pontificate and I added 536 to x and 537 to y but checker said it is wrong. Second addidion result is 1017, so I tried 101 and 102, but it was wrong too. Can you give me some advice?

Regards from Poland,
Michał



"""


def analyze_file(fname):
	f = open(fname)
	lines = f.readlines()
	f.close()
	in_papa_info = 0
	papa_info = []
	for line in lines:
		if line.startswith('<tr>'):
			in_papa_info = 1
			papa_info = []
			continue
		line = line.replace('&#160;', ' ')
		if in_papa_info:
			line = line.strip()
			if line.startswith('<td>') and line.endswith('</td>'):
				info = remove_tags(line)
				if not info and len(papa_info) == 1:
					continue
				if len(papa_info) in [1, 2]:
					info = get_int(get_date(info))
				papa_info.append(info)
		if '</tr>' in line:
			in_papa_info = 0
			add_papa_info(papa_info)
			papa_info = []
	add_papa_info(papa_info)
	print('\n\n-----\n')
	for p in PAPAS_INFO:
		print(p, len(p))


analyze_file("lista_papiezy.html")
