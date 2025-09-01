import requests

r = requests.get("https://xkcd.com/3135/")
print(r)
print(" dir gives attributes and methods of r object")
print(dir(r))  # this gives attributes and methods of r object
print("help gives complete documentation of attributes and methods of r object")
print(help(r))
print("text gives text response of r object")
print(r.text)
print("Status code")
print(r.status_code)

"""
In requests module r.ok gives everything true thats greater than 400 means it will only take client and server
error as error
"""
print(r.ok)
print("headers")
print(r.headers)
print("cookies")
print(r.cookies)

