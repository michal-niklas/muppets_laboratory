"""Demoler, demoler la estacion del tren
Echemos abajo la estacion del tren
Nos gusta volar la estacion del tren (demoler, demoler, demoler, demoler)

Zburzyć, zburzyć dworzec kolejowy
Zburzmy dworzec kolejowy
Lubimy wysadzać dworzec kolejowy (burzyć, burzyć, burzyć, burzyć, burzyć)

"""

TRANSLATE_FROM = [
	"Demoler, demoler la estacion del tren",
	"Echemos abajo la estacion del tren",
	"Nos gusta volar la estacion del tren",
	"Demoler",
	"demoler",
	]

TRANSLATE_TO = [
	"Zburzyć, zburzyć dworzec kolejowy",
	"Zburzmy dworzec kolejowy",
	"Lubimy wysadzać dworzec kolejowy",
	"Zburzyć",
	"zburzyć",
	]

def translate_line(line):
	r = line
	for i in range(len(TRANSLATE_FROM)):
		r = r.replace(TRANSLATE_FROM[i], TRANSLATE_TO[i])
	return r


def main():
	f_in = open('demoler_es.txt', 'r', encoding='UTF-8')
	f_out = open('demoler_pl.txt', 'w', encoding='UTF-8')
	for line in f_in.readlines():
		f_out.write(translate_line(line))
	f_in.close()
	f_out.close()


main()
