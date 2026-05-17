Feature: delete note by ID

  @cleanup
  Scenario: delete note by valid id
    Given there is valid title and content
    When create a note
    And send request to delete note by valid id
    Then the response status_code should be 200

  Scenario: delete note by invalid id
    Given there is invalid id
    And there is valid title and content
    When send request to delete note by invalid id
    Then the response status_code should be 404