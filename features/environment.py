from src.api.note_api import NoteAPI

def after_scenario(context, scenario):
    if "cleanup" in scenario.tags:
        user = NoteAPI()
        data_note = context.response.json()
        if isinstance(data_note, dict):
            id = data_note.get("id")
        else:
            id = data_note[0].get("id")
        user.delete_note(id)
    pass
