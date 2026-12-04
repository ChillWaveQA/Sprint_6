import random


class GenerateNumber:

    def generate_phone_number():
        digits = ''.join(str(random.randint(0, 9)) for x in range(10))
        return f'+7{digits}'
