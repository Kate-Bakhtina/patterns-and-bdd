import requests
from src.api.factories import NoteFactory


class NoteAPI:

    BASE_URL = "http://127.0.0.1:8000/notes"

    def __init__(self):
        self.faker = NoteFactory()

    def get_notes(self):
        return requests.get(self.BASE_URL)

    def create_note(self, **kwargs):
        return requests.post(self.BASE_URL, json=kwargs)

    def get_note(self, id):
        return requests.get(self.BASE_URL + f"/{id}")

    def put_note(self, id, **kwargs):
        return requests.put(self.BASE_URL + f"/{id}", json=kwargs)

    def delete_note(self, id):
        return requests.delete(self.BASE_URL + f"/{id}")

