from faker import Faker

class NoteFactory:

    def __init__(self):
        self.fake = Faker('ru_RU')

    def get_valid_title(self):
        return self.fake.sentence(nb_words=2, variable_nb_words=False).rstrip('.')


    def get_valid_content(self):
        return self.fake.sentence(nb_words=2, variable_nb_words=False).rstrip('.')

    def get_number(self):
        return self.fake.random_int(min=1, max=9)


