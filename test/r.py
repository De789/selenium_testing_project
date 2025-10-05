import requests

url="https://fakerestapi.azurewebsites.net/api/v1/Activities/"
head={'Accept':'text/plain'}
result=requests.get(url,headers=head)
print(result.json())
assert result.status_code==200







