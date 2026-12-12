# прокси: контроль доступа к управлению сейфом

class Safe:
    def unlock(self):
        print("Сейф открыт")


class SafeProxy:
    def __init__(self, has_pin):
        self.has_pin = has_pin
        self.safe = Safe()

    def unlock(self):
        if self.has_pin:
            self.safe.unlock()
        else:
            print("Неверный пин-код, доступ запрещен")


attempt1 = SafeProxy(True)
attempt1.unlock()

attempt2 = SafeProxy(False)
attempt2.unlock()


# мост: тип оповещения и канал отправки

class SmsChannel:
    def send_text(self, text):
        return f"SMS: {text}"


class PushChannel:
    def send_text(self, text):
        return f"Push: {text}"


class MotionAlert:
    def __init__(self, channel):
        self.channel = channel

    def notify(self):
        print(self.channel.send_text("обнаружено движение у входа"))


class LeakAlert:
    def __init__(self, channel):
        self.channel = channel

    def notify(self):
        print(self.channel.send_text("зафиксирована протечка воды"))


alert1 = MotionAlert(SmsChannel())
alert1.notify()

alert2 = LeakAlert(PushChannel())
alert2.notify()


# адаптер: подключение старого термостата к новому интерфейсу

class LegacyThermostat:
    def set_legacy_temp(self, degrees):
        print(f"Температура установлена на {degrees}C")


class ThermostatAdapter:
    def __init__(self, thermostat):
        self.thermostat = thermostat

    def set_temperature(self, degrees):
        self.thermostat.set_legacy_temp(degrees)


thermostat = ThermostatAdapter(LegacyThermostat())
thermostat.set_temperature(22)