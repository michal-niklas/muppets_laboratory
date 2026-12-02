import sqlite3
import StringIO
import csv

# Create a database /tmp/movies.db using SQLite3
# Create a table in it called "MOVIES"
# Insert data


def create_db(fname):
	return sqlite3.connect(fname)


def create_table(db):
	c = db.cursor()
	c.execute("DROP TABLE IF EXISTS MOVIES")
	c.execute("CREATE TABLE MOVIES (name text, year integer, rating integer)")
	db.commit()


MOVIES_INFO = """Name 	Year 	Rating
Rise of the Planet of the Apes 	2011 	77
Dawn of the Planet of the Apes 	2014 	91
Alien 	1979 	97
Aliens 	1986 	98
Mad Max 	1979 	95
Mad Max 2: The Road Warrior 	1981 	100
"""


def insert_sql_data(db):
	c = db.cursor()
	info = MOVIES_INFO.replace(' \t', '\t')
	f = StringIO.StringIO(info)
	reader = csv.DictReader(f, delimiter='\t')
	c.execute('DELETE FROM MOVIES')
	for row in reader:
		c.execute('INSERT INTO MOVIES VALUES (?,?,?)', (row['Name'], row['Year'], row['Rating']))
	db.commit()


def show_sql_data(db):
	c = db.cursor()
	print('-' * 20)
	for row in c.execute('SELECT * FROM MOVIES'):
		print row
	print('-' * 20)


def main(show_data=0):
	db = create_db('/tmp/movies.db')
	create_table(db)
	insert_sql_data(db)
	if show_data:
		show_sql_data(db)
	db.close()


main()
