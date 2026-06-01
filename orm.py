import _sqlite3
from pathlib import Path

class DB:
    def __init__(self,name_DB: str ,name_table: str) -> None:
        self.name_DB =  name_DB 
        self.name_table = name_table
        self.column = []
        
        
        ROOT_DIR = Path(__file__).parent
        DB_NAME = name_DB+'.sqlite3'
        DB_FILE = ROOT_DIR / DB_NAME

        self.con = _sqlite3.connect(DB_FILE)
        self.cur = self.con.cursor()
        
        try:
            self.cur.execute(
                f'CREATE TABLE {self.name_table}'
                '('
                'id INTEGER PRIMARY KEY AUTOINCREMENT'
                ')'
            )

            print(f'Tabela {self.name_table} criada!')
        except:
            print('ERRO: Tabela não criada')
        
    def add_col(self,column_name: str, column_type: str, constraint: str='') ->None:
        try:
            self.cur.execute(
                f'ALTER TABLE {self.name_table} '
                f'ADD COLUMN {column_name} {column_type.upper()}'
            )
            self.column.append(column_name)
            print(self.column)
            print(F'Coluna {column_name}({column_type.upper()}) adicionada!')
        except:
            print('ERRO: Coluna não adicionada')

    def create(self,table,*data) -> None:
        sql = (f'INSERT INTO {table}'
            f''#tentar pegar todas as colunas de uma tabela e retornar uma tupla de DEFAULT
            f'VALUES'
            f'{data}'
        )

    def select(self,data: int,table: str,where :str = '')-> None:
        where = f'WHERE {where}' if where else ''
        sql = (f'SELECT {data} FROM {table}'
               f'{where}'
        )
        self.cur.execute(sql)
        return self.cur.fetchall()

    def update(self, old_data: str|float|int|bool, new_data: str|float|int|bool, where: int)-> None:
        ...

    def delete(self, data: str, where)-> None:
        ...
    
    def delete_ALL(self,table)-> None:
        while True:
            res = input('ATENÇÃO: Isso limpará toda a tabela, voceê tem certeza (s/n)')
            if res.lower() == 's':
                try:
                    self.cur.execute(f'DROP TABLE {table}')
                    print('Tabela limpa')
                    break
                except:
                    print('ERRO: Tabela inexsitente')
                    break
            elif res.lower() == 'n':
                break
            else:
                continue
if __name__ == '__main__':
    DB = DB('A','A')
    DB.add_col('nome','TEXT')
    DB.add_col('idade','INTEGER')
    DB.add_col('altura','FLOAT')
    print('----------')
    print(DB.select('nome','A'))
    DB.delete_ALL('asdfasdfad')