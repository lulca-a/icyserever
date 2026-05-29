import _sqlite3

class DB:
    def __init__(self,name_DB: str ,name_table: str,tags: tuple[str]) -> None:
        self.name_DB =  name_DB
        self.name_DB = name_table
        self.tags = [i for i in tags]

    def create(self,data: tuple[str|int|float|bool]) -> None:
        ...

    def read(self,data:int,flag='')-> None:
        ...

    def update(self, old_data: str|float|int|bool, new_data: str|float|int|bool, where: int)-> None:
        ...

    def delete(self, data: str|float|int|bool, where)-> None:
        ...
    
    def delete_ALL(self)-> None:
        ...

if __name__ == '__main__':
    DB = DB('banco','tabela',('id','nome','idade'))
    print(DB.tags)