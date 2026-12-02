#Builder: сборка электронного письма.

from dataclasses import dataclass


# Продукт 
@dataclass(frozen=True)
class Email:
    sender: str
    to: tuple[str, ...]
    subject: str
    body: str
    cc: tuple[str, ...] = ()
    attachments: tuple[str, ...] = ()


# Строитель 
class EmailBuilder:
    def __init__(self, sender: str):
        self._sender = sender
        self._to = []
        self._cc = []
        self._subject = ""
        self._body = ""
        self._attachments = []

    def to(self, address):
        self._to.append(address)
        return self

    def cc(self, address):
        self._cc.append(address)
        return self

    def subject(self, text):
        self._subject = text
        return self

    def body(self, text):
        self._body = text
        return self

    def attach(self, filename):
        self._attachments.append(filename)
        return self

    def build(self) -> Email:
        # Проверки собраны в одном месте
        if not self._to:
            raise ValueError("Не указан ни один получатель")
        if not self._subject.strip():
            raise ValueError("Не указана тема письма")
        for address in [self._sender, *self._to, *self._cc]:
            if "@" not in address:
                raise ValueError(f"Некорректный адрес: {address}")
        return Email(
            sender=self._sender,
            to=tuple(self._to),
            subject=self._subject,
            body=self._body,
            cc=tuple(self._cc),
            attachments=tuple(self._attachments),
        )


# Директор
def make_welcome_email(builder: EmailBuilder, user_email: str, name: str) -> Email:
    return (builder
            .to(user_email)
            .subject("Добро пожаловать!")
            .body(f"Здравствуйте, {name}! Рады видеть вас.")
            .attach("rules.pdf")
            .build())


if __name__ == "__main__":
    print("Письмо цепочкой")
    email = (EmailBuilder("boss@company.ru")
             .to("anna@mail.ru")
             .to("boris@mail.ru")
             .cc("hr@company.ru")
             .subject("Отчёт за месяц")
             .body("Отчёт во вложении.")
             .attach("report.xlsx")
             .build())
    print(email)

    print(" Директор ")
    print(make_welcome_email(EmailBuilder("noreply@company.ru"),
                             "vera@mail.ru", "Вера"))

    print("Неполное письмо не создаётся")
    try:
        EmailBuilder("boss@company.ru").subject("Тема без получателя").build()
    except ValueError as e:
        print("Ошибка:", e)

    try:
        EmailBuilder("boss@company.ru").to("не-адрес").subject("Тема").build()
    except ValueError as e:
        print("Ошибка:", e)
