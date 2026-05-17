Feature: get list of notes
  Scenario: get list without notes
    Given there is not note
    When send a request to get list of notes
    Then the response status_code should be 200
    And len of list = 0

  @cleanup
  Scenario: get list with notes
    Given there is valid title and content
    When create a note
    When send a request to get list of notes
    Then the response status_code should be 200
    And len of list > 0
