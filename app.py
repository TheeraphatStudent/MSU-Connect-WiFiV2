import requests
import time

username = "66011212103"
password = "Pw@1369200033321"


# The target URL
url = "http://10.99.92.1/webAuth/index.htm"

# Query parameters included in the URL
params = {
    "http://registration.msu.ac.th/registration/formstudentinfo.php": "",
    "authresult": "User (60011212067) failed to pass the authentication, possibly due to username/password error."
}

# Headers from the raw request
headers = {
    "Host": "10.99.92.1",
    "Cache-Control": "max-age=0",
    "Accept-Language": "en-US,en;q=0.9",
    "Origin": "http://10.99.92.1",
    "Upgrade-Insecure-Requests": "1",
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    # The Referer is usually required for this type of authentication
    "Referer": "http://10.99.92.1/webAuth/index.htm?http://registration.msu.ac.th/registration/formstudentinfo.php&authresult=%55%73%65%72%20%28%36%30%30%31%31%32%31%32%30%36%37%29%20%66%61%69%6C%65%64%20%74%6F%20%70%61%73%73%20%74%68%65%20%61%75%74%68%65%6E%74%69%63%61%74%69%6F%6E%2C%20%70%6F%73%73%69%62%6C%79%20%64%75%65%20%74%6F%20%75%73%65%72%6E%61%6D%65%2F%70%61%73%73%77%6F%72%64%20%65%72%72%6F%72%2E",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive"
}

# The form data (Body)
# Note: requests will automatically URL-encode this dictionary for you.
payload = {
    "une": username,        
    "username": username,   
    "pass_wd": password, 
    "pass_word": password
}

while True:
    try:
        response = requests.post(
            url, 
            params=params, 
            headers=headers, 
            data=payload,
            timeout=10 # Good practice to add a timeout
        )

        # Check the response status
        print(f"Status Code: {response.status_code}")
        print(f"Response Body: {response.text[:200]}...") # Print first 200 chars
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
    
    time.sleep(5)


