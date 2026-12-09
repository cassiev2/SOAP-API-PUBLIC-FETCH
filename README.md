# SOAP-API-PUBLIC-FETCH

INFO U762 Interoperability Â· Module 5, Assignment Â· Llewellyn VanDelinder

## What this app does
This app is an API that uses SOAP over HTTP to call a function from the National Digital Forecast Database (NDFD) SOAP service at weather.gov which looks up the zip code and returns the latitude and longitude. The terminal version prompts for the user to provide the zip, the GET route uses the ZIP passed in the URL, and the POST route takes the zip in a JSON body. The application is written in Python and utilizes the Zeep tool for SOAP functionality. Requests and replies travel over HTTP as XML wrapped in a SOAP envelope.

## Requirements
- Python 3 
- Git
- Packages: zeep, lxml, flask

## Initial Setup

### Clone the repo
- Open a terminal and set the directory to where you keep your projects
- Clone the repo, run: `git clone https://github.com/cassiev2/SOAP-API-PUBLIC-FETCH.git`
- Change to the new folder: `cd SOAP-API-PUBLIC-FETCH`

### Create the virtual environment
- Create the "venv" folder with Python's built-in venv package, run: `python -m venv venv`
- Enter the virtual environment, run: `.\venv\Scripts\activate`
- Confirm the prompt looks like this: "(venv) PS D:\GitHub\SOAP-API-PUBLIC-FETCH>"

### Install the app required packages to the virtual environment
- Run: `python -m pip install -r requirements.txt`

## How to run it
- Open a terminal in the repo folder and enter the virtual environment: `.\venv\Scripts\activate`
- Start the app, run: `python app.py`
- Leave this terminal (terminal 1) running
- Open a second command prompt terminal (terminal 2) for running the CURL commands

## How it works
- soap_client.py: points to the WSDL and the NDFD endpoint, validates the ZIP, calls the SOAP service, parses the reply, validates the results, and creates the error messages
- app.py: the Flask API, defines the GET and POST routes
- requirements.txt: A text list of all packages required by the app, created within the virtual environment with this command: python -m pip freeze > requirements.txt. See '### Install the app required packages to the virtual environment' for use. 

## Test results
### RULE MESSAGE: Error messages show "-- INVALID --" plus the specific reason
### RULE: Zip required and must be 5 digits
```
curl http://127.0.0.1:5000/location/hello
{
  "error": "-- INVALID -- Validation error: ZIP code must be five digits."
}
```
```
curl -X POST http://127.0.0.1:5000/location -H "Content-Type: application/json" -d "{\"zip\":\"\"}"
{
  "error": "-- INVALID -- Validation error: ZIP code is required."
}
```
### RULE: Latitude and Longitude within real world values
- Latitude response within -90 to 90, and Longitude response within -180 to 180
- NOTE: failure was forced by setting temporary test latitude to max 30 instead of 90
```
curl http://127.0.0.1:5000/location/29172
{
  "error": "-- INVALID -- Invalid latitude value: 33.9915"
}
```
### RULE: No response data handling
- An empty reply means no data was found or returned for that ZIP
```
curl http://127.0.0.1:5000/location/00000
{
  "error": "-- INVALID -- No data found for the ZIP code 00000."
}
```
### VALID TEST
```
curl -X POST http://127.0.0.1:5000/location -H "Content-Type: application/json" -d "{\"zip\":\"29172\"}"
{
  "latitude": 33.9915,
  "longitude": -81.0814,
  "zip_code": "29172"
}
```

## Reflection
See [REFLECTION.md](REFLECTION.md).

