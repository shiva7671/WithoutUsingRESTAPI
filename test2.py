import requests

base_url = "http://127.0.0.1:8000/"
end_point = "cbv-json-api2"

print("Data from the Django Application")
print("=" * 40)
response1 = requests.get(base_url + end_point)
data1 = response1.json()
print(data1)
print("-" * 40)

response2 = requests.post(base_url + end_point)
data2 = response2.json()
print(data2)
print("-" * 40)

response3 = requests.put(base_url + end_point)
data3 = response3.json()
print(data3)
print("-" * 40)

response4 = requests.delete(base_url + end_point)
data4 = response4.json()
print(data4)
print("=" * 40)

