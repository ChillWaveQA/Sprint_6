import random

from data import ADDRESSES, LAST_NAMES, NAMES


class GenerateData:

    def generate_phone_number(self):
        digits = ''.join([str(random.randint(0, 9)) for _ in range(10)])
        return f'+7{digits}'

    def personal_data(self):
        return {
            "name": random.choice(NAMES),
            "last_name": random.choice(LAST_NAMES),
            "address": random.choice(ADDRESSES),
            "phone_number": self.generate_phone_number()
        }
