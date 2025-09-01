import requests
#https://httpbin.org/#/
url = "https://httpbin.org/bearer"
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
headers = {
    "Authorization": f"Bearer {token}"
}
r= requests.get(url,headers=headers)
print(r.status_code)
print(r.text)