# Стратегия: способ оплаты заказа

class CardPayment:
    def pay(self, amount):
        print(f"Оплата {amount} руб. банковской картой")


class CashPayment:
    def pay(self, amount):
        print(f"Оплата {amount} руб. наличными при получении")


class OrderPayment:
    def __init__(self, strategy):
        self.strategy = strategy

    def checkout(self, amount):
        self.strategy.pay(amount)


order = OrderPayment(CardPayment())
order.checkout(1500)

order.strategy = CashPayment()
order.checkout(2300)


# Цепочка обязанностей: проверка/обработка запроса по заказу

class SupportOperator:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, issue):
        if issue == "Адрес доставки":
            print("Оператор сменил адрес доставки")
        elif self.next_handler is not None:
            self.next_handler.handle(issue)
        else:
            print("Запрос не обработан")


class WarehouseManager:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, issue):
        if issue == "Брак товара":
            print("Менеджер склада оформил возврат")
        elif self.next_handler is not None:
            self.next_handler.handle(issue)
        else:
            print("Запрос не обработан")


class FallbackHandler:
    def handle(self, issue):
        print("Запрос не обработан")


fallback = FallbackHandler()
warehouse = WarehouseManager(fallback)
operator = SupportOperator(warehouse)

operator.handle("Адрес доставки")
operator.handle("Брак товара")
operator.handle("Потеряна посылка")


# Итератор: последовательная выдача товаров из заказа

class OrderItemsIterator:
    def __init__(self, items):
        self.items = items
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.items):
            raise StopIteration

        item = self.items[self.index]
        self.index += 1
        return item


items = OrderItemsIterator(["Мышь", "Клавиатура", "Коврик"])

for item in items:
    print(item)