import requests

#1.Base-Url

BASE_URL='http://127.0.0.1:8000/'


#2. End-Point

END_POINT='cbv-json-api'

response=requests.get(BASE_URL+END_POINT)
print(type(response))
print(type(response.json()))

data=response.json()
print("Data From the Django Application")
print("="*40)
print(f"Employee Id Number:{data['emp_id']}")
print(f"Employee Name:{data['name']}")
print(f"Employee Role:{data['role']}")
print("="*40)
