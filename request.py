import requests

# for sending https requests
url = "https://site.com"
req = requests.get("https://google.com")

print(req) # response
print(req.status_code)
# print(req.text) gives html content
print(req.headers) # server headers
# print(req.content)  Raw bytes
print(req.url)

# When URLs have parameters

# GET

parameters = {"q": "search"}
response = requests.get("https://site.com",params=parameters)

# POST

dataToPost = {
    "username": "admin",
    "password": "adminisGAY"
}

r = requests.post("https://site.com/login",data=dataToPost)

# useful for bruteforce scripts,login testing,API interaction

# handling timeouts

requests.get(url=url)
#if server never responds,script hangs forever.

requests.get(url=url,timeout=3)
# waits for 3 seconds

# Error Handling

try:
    requests.get(url=url,timeout=3)
except requests.exceptions.RequestException:
    print("Request Failed")

#  ConnectionError->server unreachable,Timeout->slow server,TooManyRedirects->redirect loop

# JSON

r = requests.get("https://api.github.com")
data = r.json()
print(data)
# Here data becomes a python dictionary.

# Cookies

r = requests.get(url)
print(r.cookies)

cookies = {"session_id": "abc123"}
requests.get(url, cookies=cookies)
# Used in authentication testing.

# Redirect handling

requests.get(url, allow_redirects=False)
# allows us to find hidden endpoints