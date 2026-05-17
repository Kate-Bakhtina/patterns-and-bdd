Feature: create a note
  @cleanup
  Scenario: creation a note with valid values
    Given there is valid title and content
    When create a note
    Then the response status_code should be 200


  Scenario: creation a note without title
    Given there is a valid content, but there is not title
    When create a note without title
    Then the response status_code should be 422
