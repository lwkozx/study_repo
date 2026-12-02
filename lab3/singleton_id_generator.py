#Singleton: генератор уникальных идентификаторов.

import threading


class IdGenerator:
    _instance = None
    _instance_lock = threading.Lock()  # замок для создания экземпляра

    def __new__(cls):
        with cls._instance_lock:
            if cls._instance is None:
                obj = super().__new__(cls)
                obj._counter = 0
                obj._counter_lock = threading.Lock()  # замок для счетчика
                cls._instance = obj
        return cls._instance

    def next_id(self, prefix: str = "id") -> str:
        # Единственный объект сам по себе не делает методы потокобезопасными поэтому изменение счётчика тоже защищаем замком.
        with self._counter_lock:
            self._counter += 1
            return f"{prefix}-{self._counter:04d}"


# Две "независимые" части программы, обе обращаются к генератору
class UserService:
    def create_user(self):
        return IdGenerator().next_id("user")


class OrderService:
    def create_order(self):
        return IdGenerator().next_id("order")


if __name__ == "__main__":
    print(" Два сервиса, один счётчик")
    users, orders = UserService(), OrderService()
    print(users.create_user())    # user-0001
    print(orders.create_order())  # order-0002
    print(users.create_user())    # user-0003
    print("Один генератор:", IdGenerator() is IdGenerator())

    print("10 потоков x 100 ID")
    result = []

    def worker():
        gen = IdGenerator()
        for _ in range(100):
            result.append(gen.next_id())

    threads = [threading.Thread(target=worker) for _ in range(10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print("Всего выдано:", len(result))
    print("Уникальных  :", len(set(result)))  # 1003 - 3 = ровно 1000 новых
