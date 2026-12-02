#Abstract Factory: семейство для работы с СУБД.

from abc import ABC, abstractmethod


#  Контракты продуктов 
class Connection(ABC):
    @abstractmethod
    def connect(self) -> str:
        pass


class QueryBuilder(ABC):
    @abstractmethod
    def select_by_id(self, table: str) -> str:
        pass

    @abstractmethod
    def insert(self, table: str, columns: list[str]) -> str:
        pass


#  Семейство SQLite 
class SqliteConnection(Connection):
    def connect(self):
        return "SQLite: открыт файл app.db"


class SqliteQueryBuilder(QueryBuilder):
    def select_by_id(self, table):
        return f"SELECT * FROM {table} WHERE id = ?"  # плейсхолдер "?"

    def insert(self, table, columns):
        marks = ", ".join("?" for _ in columns)
        return f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({marks})"


#  Семейство PostgreSQL 
class PostgresConnection(Connection):
    def connect(self):
        return "PostgreSQL: подключение к localhost:5432"


class PostgresQueryBuilder(QueryBuilder):
    def select_by_id(self, table):
        return f"SELECT * FROM {table} WHERE id = %s"  # плейсхолдер "%s"

    def insert(self, table, columns):
        marks = ", ".join("%s" for _ in columns)
        # у PostgreSQL можно сразу получить id новой записи
        return (f"INSERT INTO {table} ({', '.join(columns)}) "
                f"VALUES ({marks}) RETURNING id")


#  Абстрактная фабрика 
class DatabaseFactory(ABC):
    @abstractmethod
    def create_connection(self) -> Connection:
        pass

    @abstractmethod
    def create_query_builder(self) -> QueryBuilder:
        pass


class SqliteFactory(DatabaseFactory):
    def create_connection(self):
        return SqliteConnection()

    def create_query_builder(self):
        return SqliteQueryBuilder()


class PostgresFactory(DatabaseFactory):
    def create_connection(self):
        return PostgresConnection()

    def create_query_builder(self):
        return PostgresQueryBuilder()


#  Клиент 
class UserRepository:
    #Не знает, какая это СУБД, и не содержит ни одного if по типу БД

    def __init__(self, factory: DatabaseFactory):
        self.connection = factory.create_connection()
        self.query = factory.create_query_builder()

    def describe(self):
        return [
            self.connection.connect(),
            self.query.select_by_id("users"),
            self.query.insert("users", ["name", "email"]),
        ]


if __name__ == "__main__":
    for factory in (SqliteFactory(), PostgresFactory()):
        print(f"--- {type(factory).__name__} ---")
        for line in UserRepository(factory).describe():
            print(line)
