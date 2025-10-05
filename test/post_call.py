import requests

##post method :
url="https://fakerestapi.azurewebsites.net/api/v1/Activities/"
head={'Accept':'text/plain',"Content-type":"application/json"}
payload={'id': 10, 'title': "New book 1", 'dueDate': '0001-01-01T00:00:00', 'completed': False}
post_result=requests.post(url,headers=head,json=payload)
data=post_result.json()
print(data["id"])
print(data['title'])