import sqlite3

class DBProxy():
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = sqlite3.connect(db_name)
        self.connection.execute('''
                                   CREATE TABLE IF NOT EXISTS scores(
                                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                                   name TEXT NOT NULL,
                                   map TEXT NOT NULL,
                                   time INTEGER NOT NULL,
                                   points INTEGER NOT NULL,
                                   date TEXT NOT NULL
                                   )
                                '''
                                )
        self.connection.row_factory = lambda cursor, row:{col[0]:row[i] for i, col in enumerate(cursor.description)}
    def save(self, score_dict: dict):
        #Inserir no DB
        self.connection.execute('INSERT INTO scores (name, map, time, points, date) VALUES (:name, :map, :time, :points, :date)', score_dict)
        self.connection.commit()

    def retrieve(self) -> list:
        #Retorna o top 10 dos resultados (os mais rápidos)
        return self.connection.execute('SELECT * FROM scores ORDER BY time').fetchall()

    def close(self):
        #Fechar conexão com DB
        return self.connection.close()