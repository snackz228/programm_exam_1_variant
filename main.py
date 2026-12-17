#Программа должна:
#Прочитать данные из файла V_1_data.json;
#Обработать данные в соответствии с заданием;
#Записать результат в файл result.json.
#Задание
#Посчитать кол-во заказов по каждому статусу;
#Найти клиента с наибольшей суммой уже доставленных заказов, вывести имя клиента и сумму всех доставленных заказов;
#Посчитать общую сумму всех доставленных заказов;
#Найти самый быстро доставленный заказ(заказы), вывести дату оформления заказа, кол-во дней, потраченных на доставку, дату прибытия доставки и имя покупателя.
#Записать результаты в файл result.json
#Примечание
#order_uuid - приватный атрибут класса

#импортируем библ json
import json

#создаем класс ордер
class Order:
    def __init__(self, data):
        self.__order_uuid = data["order_uuid"]
        self.customer = data["customer"]
        self.status = data["status"]
        self.price = data["price"]
        self.start = data["start_date"]
        self.end = data["end_date"]
        self.days = data["delivery_days"]

    def delivery_info(self):
        return {
            "customer": self.customer,
            "start_date": self.start,
            "delivery_days": self.days,
            "end_date": self.end
        }

#теперь создаем функцию которая прочитает файл v_1_data.json(я скопировал данные из файла исходного json и создал новый файл здесь в pycharm под тем же именем
def read():
    with open("V_1_data.json", "r", encoding="utf-8") as file:
        return json.load(file)

#теперь короче эта функция для calculate
def calculate(data):

    statuses = {}

    customers = {}

    total = 0

    fastest = []

    min_days = None

    for row in data:
        order = Order(row)

        # Подсчет статусов заказов
        status = order.status
        statuses[status] = statuses.get(status, 0) + 1
        #проверка на статус доставлен
        if status == "Доставлен":
            name = order.customer
            customers[name] = customers.get(name, 0) + order.price
            total += order.price

            # Поиск самой быстрой доставки
            if min_days is None or order.days < min_days:
                min_days = order.days
                fastest = []

            if order.days == min_days:
                fastest.append(order.delivery_info())

    best_customer = None

    if customers:
        best = max(customers, key=customers.get)
        best_customer = {"customer": best, "total": customers[best]}

    return {
        "statuses": statuses,
        "best_customer": best_customer,
        "total": total,
        "fastest": fastest
    }

#в конце сохр резулт и делаем так чтоб данные записались в файл result.json
def save(result):
    with open("result.json", "w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)


try:
    data = read()
    result = calculate(data)
    save(result)
    print(result)

except FileNotFoundError:
    print("Файл V_1_data.json не найден")
except json.JSONDecodeError:
    print("Неправильный формат JSON в V_1_data.json")
except KeyError:
    print("Не найден такой ключ в файле V_1_data.json")