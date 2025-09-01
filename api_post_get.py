# website https://httpbin.org/
import requests
payload={
    "name":"Harshit",
    "email":"hmhmishra@gmail.com"}

"""r= requests.get("https://httpbin.org/get",params=payload)
print(r.status_code)
print(r.text)
print(r.url)
print(r.headers)"""

#check values on form key for post data
r=requests.post("https://httpbin.org/post",data=payload)
print(r.status_code)
print(r.text)
print(r.json())