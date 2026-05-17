Feature: put note by ID

  @cleanup
  Scenario: put note by valid id
    Given there is valid title and content
    When create a note
    Given there is valid title and content
    When send request to put note by valid id
    Then the response status_code should be 200

  Scenario: put note by invalid id
    Given there is invalid id
    And there is valid title and content
    When send request to put note by invalid id
    Then the response status_code should be 404
