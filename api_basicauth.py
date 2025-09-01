#https://httpbin.org/#/
import requests

r=requests.get("https://httpbin.org/basic-auth/hmishra/testing",auth=("hmishra","testing"))
print(r.status_code)
print(r.text)
