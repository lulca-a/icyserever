import _sqlite3
from pathlib import Path

class DB:
    def __init__(self,name_DB: str ,name_table: str) -> None:
        self.name_DB =  name_DB 
        self.name_table = name_table
        self.column = ''
        
        
        ROOT_DIR = Path(__file__).parent
        DB_NAME = name_DB+'.sqlite3'
        DB_FILE = ROOT_DIR / DB_NAME

        self.con = _sqlite3.connect(DB_FILE)
        self.cursor = self.con.cursor()
        
        try:
            self.cursor.execute(
                f'CREATE TABLE {self.name_table}'
                '('
                'id INTEGER PRIMARY KEY AUTOINCREMENT'
                ')'
            )

            print(f'Tabela {self.name_table} criada!')
        except _sqlite3.OperationalError as e:
            if "already exists" in str(e):
                print('ATENÇÃO: Tabela já existente')
                self.cursor.execute(f"SELECT name, type FROM pragma_table_info('{self.name_table}')")
                self.column = [i[0] for i in self.cursor.fetchall()]
            else:
                raise


    def do_it(self):
        self.con.commit()
        self.cursor.close()

    def add_col(self,column_name: str, column_type: str, constraint: str='') ->None:
            if column_name not in self.column:
                try:
                    self.cursor.execute(
                    f'ALTER TABLE {self.name_table} '
                    f'ADD COLUMN {column_name} {column_type.upper()}'
                )
                    self.cursor.execute(
                        f"SELECT name, type FROM pragma_table_info('{self.name_table}')"
                    )
                    self.column = [i[0] for i in self.cursor.fetchall()]
                except:
                    print('ERRO: Coluna não criada')
            else:
                print('ATENÇÃO: Coluna já existente')

            print(self.column)

    def create(self,table,*data) -> None:
        placeholder =('?, '*len(data))[:-2]
        print(data)
        print(self.column[1:])
        sql = (f"INSERT INTO {self.name_table} {tuple(i for i in self.column[1:])} VALUES ({placeholder}) {data}"
        )#o problema está em formatar as strings
        print(sql)
        # self.cursor.execute(sql)
    def select(self,data: int,table: str,where :str = '')-> None:
        where = f'WHERE {where}' if where else ''
        sql = (f'SELECT {data} FROM {table}'
               f'{where}'
        )
        self.cursor.execute(sql)
        data = self.cursor.fetchall()
        return data

    def update(self, old_data: str|float|int|bool, new_data: str|float|int|bool, where: int)-> None:
        ...

    def delete(self, data: str, where)-> None:
        ...
    
    def delete_ALL(self,table)-> None:
        while True:
            res = input('ATENÇÃO: Isso limpará toda a tabela, você tem certeza (s/n)')
            if res.lower() == 's':

                try:
                    self.cursor.execute(f'DROP TABLE {table}')
                    print('Tabela limpa')
                    break
                except:
                    print('ERRO: Tabela não existe')

            elif res.lower() == 'n':
                break
            else:
                continue
if __name__ == '__main__':
    DB = DB('A','A')
    # DB.add_col('nome','TEXT')
    # DB.add_col('idade','INTEGER')
    DB.add_col('altura','FLOAT')
    # print('----------')
    # DB.delete_ALL('A')
    print(DB.select('nome','A'))
    DB.create('A','Luca', 25 ,1.8)
    DB.do_it()