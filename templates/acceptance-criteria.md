# Acceptance criteria checklist

Apply relevant checks, not every line to every story.

## Behaviour
- [ ] Primary success path
- [ ] Alternate paths and boundary conditions
- [ ] Validation and business rules
- [ ] Error messages and recovery
- [ ] Permissions and role differences
- [ ] Empty, duplicate, delayed or missing data

## Quality and controls
- [ ] Performance / capacity
- [ ] Availability / resilience
- [ ] Security and authorisation
- [ ] Privacy and data minimisation
- [ ] Accessibility / usability
- [ ] Audit trail / traceability
- [ ] Monitoring / operational support
- [ ] Retention / deletion, where relevant

## Testability
- [ ] Observable expected result
- [ ] Preconditions and test data identified
- [ ] Given/When/Then or equivalent is unambiguous
- [ ] No implementation detail unless required by a constraint
- [ ] Product owner, engineering and test perspectives reviewed

## Example
Given an authorised user has a valid account  
When they submit a complete and valid request  
Then the system confirms receipt and provides a unique reference  
And the action is recorded for audit and operational traceability.
