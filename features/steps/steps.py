from behave import given, when, then
from src.api.note_api import NoteAPI
from src.api.factories import NoteFactory


@given("there is valid title and content")
def step_valid_title_and_content(context):
    data = NoteFactory()
    context.payload = dict(title=data.get_valid_title(), content=data.get_valid_content())

@when("create a note")
def step_create_note(context):
    user = NoteAPI()
    context.response = user.create_note(**context.payload)

@then("the response status_code should be 200")
def step_response_status_code_200(context):
    assert context.response.status_code == 200


@given("there is a valid content, but there is not title")
def step_content_without_title(context):
    data = NoteFactory()
    context.payload = dict(content=data.get_valid_content())

@when("create a note without title")
def step_create_note_without_title(context):
    user = NoteAPI()
    context.response = user.create_note(**context.payload)

@then("the response status_code should be 422")
def step_response_status_code_422(context):
    assert context.response.status_code == 422

@given("there is not note")
def step_there_is_not_note(context):
    pass

@when("send a request to get list of notes")
def step_get_empty_list(context):
    user = NoteAPI()
    context.response = user.get_notes()

@then("len of list = 0")
def step_get_len_of_empty_list(context):
    assert len(context.response.json()) == 0

@then("len of list > 0")
def step_get_len_of_full_list(context):
    assert len(context.response.json()) > 0

@when("send a request to get note by ID")
def step_send_a_request_to_get_note_by_ID(context):
    user = NoteAPI()
    id = context.response.json().get("id")
    context.data_note_by_id = user.get_note(id)

@then("ID from response = ID of note")
def step_id_from_response_equal_to_id_of_note(context):
    id_of_note = context.response.json().get("id")
    id_from_response = context.data_note_by_id.json().get("id")
    assert id_of_note == id_from_response

@given("there is invalid id")
def step_there_is_invalid_id(context):
    data_note = NoteFactory()
    context.invalid_id = data_note.get_number()

@when("send a request to get note by invalid ID")
def step_send_a_request_to_get_note_by_invalid_id(context):
    user = NoteAPI()
    context.response = user.get_note(context.invalid_id)

@then("the response status_code should be 404")
def step_the_response_status_code_should_be_404(context):
    assert context.response.status_code == 404

@when("send request to put note by valid id")
def step_send_request_to_put_note_by_valid_id(context):
    user = NoteAPI()
    id = context.response.json().get("id")
    context.response = user.put_note(id, **context.payload)

@when("send request to put note by invalid id")
def step_send_request_to_put_note_by_invalid_id(context):
    user = NoteAPI()
    context.response = user.put_note(context.invalid_id, **context.payload)

@when("send request to delete note by valid id")
def step_send_request_to_delete_note_by_valid_id(context):
    user = NoteAPI()
    id = context.response.json().get("id")
    context.response = user.delete_note(id)

@when("send request to delete note by invalid id")
def step_send_request_to_delete_note_by_invalid_id(context):
    user = NoteAPI()
    context.response = user.delete_note(context.invalid_id)