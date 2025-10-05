import requests

##put method 

# before update
url="https://fakerestapi.azurewebsites.net/api/v1/Activities/9"
head={'Accept':'text/plain'}
post_result=requests.get(url,headers=head)
print(post_result.json())



#after update
head_put={'Accept':'text/plain',"Content-type":"application/json"}
payload={'id': 12, 'title': "This is new book available", 'dueDate': '0001-01-01T00:00:00', 'completed': True}
response_put=requests.put(url,headers=head_put,json=payload)
data_put=response_put.json()
print(data_put)
print(data_put['title'])