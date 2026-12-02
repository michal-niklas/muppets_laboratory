Define simple function that makes all changes for single string. In this caste it replaces simple quote with two single quotes and adds quotes at ends of the string.

	def convert_str(s):
		s = s.replace("'", "''")
		return "'%s'" % (s)

	tab = ["This is user's", "B"]
	print('[%s]' % (', '.join([convert_str(s) for s in tab])))

`[convert_str(s) for s in tab]` makes list with changed strongs

`', '.join(...)` joins the list using `, `


PS It looks like escaping string for SQL query. If so then better use PreparedStatement to separate query from data.


Hej,

Widzę że odwiedziłeś goleniowski "żółty domek". Czy była tam pani Ewa, czy ktoś inny? Są tam pewne przetasowania i nie zawsze jest bardzo sympatyczna pani Ewa, a poprosiłem ją, by geokeszerom proponowała mini-konkurs z nagrodami.

=---



https://forsal.pl/swiat/aktualnosci/artykuly/8405975,wrak-krazownika-moskwa-uznany-za-obiekt-dziedzictwa-kulturowego.html
