#Factory Method: импорт данных из разных форматов.

import csv
import io
import json
from abc import ABC, abstractmethod


#  Продукты 
class Parser(ABC):
    @abstractmethod
    def parse(self, text: str) -> list[dict]:
        pass


class JsonParser(Parser):
    def parse(self, text):
        return json.loads(text)  # ожидаем список объектов


class CsvParser(Parser):
    def __init__(self, delimiter=","):
        self.delimiter = delimiter

    def parse(self, text):
        reader = csv.DictReader(io.StringIO(text), delimiter=self.delimiter)
        return list(reader)


# Создатели
class DataImporter(ABC):
    @abstractmethod
    def create_parser(self) -> Parser:
        #Фабричный метод
        pass

    def import_data(self, text: str) -> list[dict]:
        # Общий сценарий: не знает, JSON это, CSV или что-то ещё
        parser = self.create_parser()
        records = parser.parse(text)
        return [r for r in records if r.get("name")]  # выбрасываем записи без имени


class JsonImporter(DataImporter):
    def create_parser(self):
        return JsonParser()


class CsvImporter(DataImporter):
    def create_parser(self):
        return CsvParser(",")


class TsvImporter(DataImporter):
    #Новый формат: достаточно одного маленького класса.

    def create_parser(self):
        return CsvParser("\t")


if __name__ == "__main__":
    json_text = '[{"name": "Анна", "age": "20"}, {"name": "", "age": "99"}]'
    csv_text = "name,age\nБорис,21\n,50\n"
    tsv_text = "name\tage\nВера\t22\n"

    for importer, text in (
        (JsonImporter(), json_text),
        (CsvImporter(), csv_text),
        (TsvImporter(), tsv_text),
    ):
        print(type(importer).__name__, "->", importer.import_data(text))
