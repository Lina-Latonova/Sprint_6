class UserProfile:
    def __init__(self, name, surname, address, phone, metro_station, rental_date, rental_period, color, comment):
        self.name = name
        self.surname = surname
        self.address = address
        self.phone = phone
        self.metro_station = metro_station
        self.rental_date = rental_date
        self.rental_period = rental_period
        self.color = color
        self.comment = comment

# Профили пользователей, созданные с использованием класса
USER_PROFILE_1 = UserProfile(
    name="Иван",
    surname="Петров",
    address="Москва, Красная площадь, дом 1",
    metro_station="Арбатская",
    phone="+79123456789",
    rental_date="20.01.2026",
    rental_period="двое суток",
    color="Черный жемчуг",
    comment="Оставить возле подъезда"
)

USER_PROFILE_2 = UserProfile(
    name="Анна",
    surname="Смирнова",
    address="Санкт-Петербург, Невский проспект, дом 10",
    metro_station="Черкизовская",
    phone="+79876543210",
    rental_date="25.01.2026",
    rental_period="трое суток",
    color="Серая безысходность",
    comment="Курьеру позвонить за полчаса до приезда"
)

TEST_DATA_SETS = [USER_PROFILE_1, USER_PROFILE_2]
