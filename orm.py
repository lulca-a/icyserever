import _sqlite3
from pathlib import Path

class Tabela:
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

    def create(self,*data) -> None:
        col_sql = ', '.join(self.column[1:])
        
        sql = (f'INSERT INTO {self.name_table} ({col_sql}) '
               f'VALUES {data}'
        )
        self.cursor.execute(sql)
        print(f'Informação adicionada: {data}')
    def select(self,data: int,where :str = '')-> None:
        where = f'WHERE {where}' if where else ''
        sql = (f'SELECT {data} FROM {self.name_table}'
               f'{where}'
        )
        self.cursor.execute(sql)
        data = self.cursor.fetchall()
        return data

    def update(self, column:tuple,data: tuple, where: int)-> None:
        
        sql = (f'UPDATE {self.name_table} '
               f'SET {new_data} '
               f'WHERE {where}; '
               )
        print(sql)
        '''
        UPDATE TABLE
        SET nome = 'Jeferson'
        WHERE 
        '''
        # self.cursor.execute(f'UPDATE {self.name_table} '
        #     f'SET {new_data} '
        #     f'WHERE {where} ')
        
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
    Tabela = Tabela('A','A')
    # Tabela.add_col('nome','TEXT')
    # Tabela.add_col('idade','INTEGER')
    # Tabela.add_col('altura','FLOAT')
    # print('----------')
    # Tabela.delete_ALL('A')
    # print(Tabela.select('nome'))
    # Tabela.create('Luca', 25 ,1.8)
    Tabela.update('nome = Jeferson','id = 5')
    Tabela.do_it()