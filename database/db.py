import sqlite3

def connect():

	conn = sqlite3.connect("sertao_ai.db")

    return conn
