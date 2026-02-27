class Phone:
    """Класс, представляющий телефон"""
    
    def __init__(self, brand: str, model: str, price: float, color: str, storage_gb: int, is_in_stock: bool):
        """
        Инициализация телефона
        :param brand: бренд (например, "Apple")
        :param model: модель (например, "iPhone 15")
        :param price: цена в рублях
        :param color: цвет
        :param storage_gb: объём памяти в ГБ
        :param is_in_stock: наличие на складе (True/False)
        """
        self.brand = brand
        self.model = model
        self.price = price
        self.color = color
        self.storage_gb = storage_gb
        self.is_in_stock = is_in_stock
    
    def get_full_name(self) -> str:
        """Возвращает полное название телефона в формате 'Бренд Модель'"""
        return f"{self.brand} {self.model}"
    
    def apply_discount(self, discount_percent: float) -> None:
        """
        Применяет скидку к цене
        :param discount_percent: процент скидки (например, 10 для 10%)
        """
        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Скидка должна быть от 0 до 100")
        self.price -= self.price * discount_percent / 100
    
    def check_availability(self) -> str:
        """Возвращает строку о наличии товара"""
        return "В наличии" if self.is_in_stock else "Нет в наличии"
    
    def __str__(self) -> str:
        """Красивое строковое представление объекта"""
        status = self.check_availability()
        return (f"📱 {self.brand} {self.model} ({self.color}, {self.storage_gb} ГБ) — "
                f"{self.price:.2f} руб. — {status}")


# Демонстрация работы класса
if __name__ == "__main__":
    # Создаём несколько экземпляров
    phone1 = Phone("Apple", "iPhone 15 Pro", 119990.0, "Natural Titanium", 256, True)
    phone2 = Phone("Samsung", "Galaxy S24 Ultra", 99990.0, "Titanium Black", 512, True)
    phone3 = Phone("Google", "Pixel 8", 69990.0, "Obsidian", 128, False)
    phone4 = Phone("Xiaomi", "14 Ultra", 89990.0, "White", 512, True)
    
    # Выводим информацию о телефонах
    print("=" * 60)
    print("Исходные данные:")
    print("=" * 60)
    for phone in [phone1, phone2, phone3, phone4]:
        print(phone)
    
    # Демонстрация методов
    print("\n" + "=" * 60)
    print("Демонстрация методов:")
    print("=" * 60)
    
    # get_full_name
    print(f"get_full_name для phone1: {phone1.get_full_name()}")
    
    # apply_discount
    print(f"\nПрименяем скидку 15% к телефону {phone2.brand} {phone2.model}:")
    print(f"Цена до скидки: {phone2.price:.2f} руб.")
    phone2.apply_discount(15)
    print(f"Цена после скидки: {phone2.price:.2f} руб.")
    
    # check_availability
    print(f"\nПроверка наличия:")
    print(f"{phone1.get_full_name()} — {phone1.check_availability()}")
    print(f"{phone3.get_full_name()} — {phone3.check_availability()}")
    
    # Попробуем применить некорректную скидку
    print("\n" + "=" * 60)
    print("Проверка обработки ошибок:")
    print("=" * 60)
    try:
        phone4.apply_discount(150)  # Скидка 150% - ошибка
    except ValueError as e:
        print(f"Ошибка: {e}")
    
    # Финальное состояние
    print("\n" + "=" * 60)
    print("Финальное состояние:")
    print("=" * 60)
    for phone in [phone1, phone2, phone3, phone4]:
        print(phone)