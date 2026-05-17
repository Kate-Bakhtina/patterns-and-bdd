Feature: get note by ID
  @cleanup
  Scenario: get note by valid ID
    Given there is valid title and content
    When create a note
    When send a request to get note by ID
    Then the response status_code should be 200
    And ID from response = ID of note

  Scenario: get note by invalid ID
    Given there is invalid id
    When send a request to get note by invalid ID
    Then the response status_code should be 404