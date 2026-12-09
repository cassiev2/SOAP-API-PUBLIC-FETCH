# Reflection: SOAP-API-PUBLIC-FETCH

## EXPLAIN THE STEPS
Phase 1: follow the example exactly and test. Phase 2: find SOAP service, build and test basic request and receive using terminal (most effort) Phase 3: Built and tested the validation and error messages.  Phase 4: created the Flask API with the GET and POST functionality. Phase 5: additional testing, refinement, and documentation.

## WHAT SURPRISED ME
### Sudden failure of my initial SOAP service. 
Phase 2 build was nearly complete using InterSystems SOAP Demo Service. Later the same day connection failed and the domain pointed at a completely different server. I restarted after choosing a different service.
### NDFD service requests initially failing, pointing to localhost
The NDFD service was very well documented, but I had connection issues because it was initially pointing the request to my localhost. I reviewed the WSDL file, and it seems to be something in that contract that causes it to default to localhost when it can't calculate a value. I had to put in a workaround so that the request would be directed to the right server.

## HOW DID MY CODE EVOLVE
work around for localhost issue, then added complexity and testing for responses. 

## CONCEPTS: BETTER UNDERSTANDING/LEARN MORE
In module 3 reflection, I learned JavaScript `catch` and `throw`. In this assignment I learned Python's `except` and `raise`.