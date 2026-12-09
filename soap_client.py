# soap_client.py

from zeep import Client
import xml.etree.ElementTree as ET


# ------------------------------------------------------------------
# The National Digital Forecast Database (NDFD) WSDL URL, the contract that describes the API.
WSDL_URL = "https://graphical.weather.gov/xml/SOAP_server/ndfdXMLserver.php?wsdl"

# Create a Zeep client. Internally it parses the WSDL and builds stubs.
client = Client(wsdl=WSDL_URL)
# The endpoints kept failing because the service address was pointed to localhost. This was
# added to override it and point to the correct service address.
service = client.create_service(
    "{http://localhost/xml/wsdl/ndfdXML.wsdl}ndfdXMLBinding",
    "https://graphical.weather.gov/xml/SOAP_server/ndfdXMLserver.php",
)


# ------------------------------------------------------------------
def get_location_details(zip_code: str):
    """
    Calls the LatLonListZipCode operation of the National Digital Forecast Database (NDFD)
    SOAP service, prints the ZIP and the resulting latitude and longitude to the screen,
    and returns them as a plain Python dictionary.
    """
    # zip code input validation for length, digits only, and not empty.
    if not zip_code:
        raise ValueError("Validation error: ZIP code is required.")
    if len(zip_code) != 5 or not zip_code.isdigit():
        raise ValueError("Validation error: ZIP code must be five digits.")

    # Call the SOAP operation - Zeep returns an XML string.
    xml_reply = service.LatLonListZipCode(
        zipCodeList=zip_code, XMLformat="DWML", listType=""
    )

    # Convert the XML string into a plain dict for easier use.
    root = ET.fromstring(xml_reply)
    lat_lon_list = root.findtext("latLonList")
    if not lat_lon_list or not lat_lon_list.strip(","):
        raise ValueError(f"No data found for the ZIP code {zip_code}.")
    latitude, longitude = lat_lon_list.split(",")
    dict_reply = dict(
        zip_code=zip_code, latitude=float(latitude), longitude=float(longitude)
    )
    # Validate that coordinates are real-world values.
    if dict_reply["latitude"] < -90 or dict_reply["latitude"] > 90:
        raise ValueError(f"Invalid latitude value: {dict_reply['latitude']}")
    if dict_reply["longitude"] < -180 or dict_reply["longitude"] > 180:
        raise ValueError(f"Invalid longitude value: {dict_reply['longitude']}")

    print(f"\nZIP Code: {zip_code}")
    print(f"Latitude: {dict_reply['latitude']}")
    print(f"Longitude: {dict_reply['longitude']}")
    return dict_reply


# ------------------------------------------------------------------
if __name__ == "__main__":
    # Ask the user for a five-digit ZIP code.
    zip_code = input("Enter a five-digit ZIP code: ").strip()
    try:
        get_location_details(zip_code)
    except Exception as exc:
        print(f"-- INVALID -- {exc}")
