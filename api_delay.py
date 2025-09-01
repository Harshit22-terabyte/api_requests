import requests
#https://httpbin.org/#/
r= requests.get("https://https.or/delay/6",timeout=3)  # this will give error if /delay/1 then it will pass
print(r.status_code)

