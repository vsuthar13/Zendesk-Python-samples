#Using Authorization code

import json
import requests
data={
        'grant_type': "authorization_code",
        'code': "XX", #response code that you will get when you hit URL- https://{subdomain}-zendesk.com/oauth/authorizations/new?response_type=code&redirect_uri=http://localhost:8080/callback&client_id={unique-id}&scope=read%20write
        'client_id': "XX", #name of your oauth client in Zendesk
        'client_secret': 'XX', #Secret value from your oauth client in Zendesk
        'redirect_uri': "http://localhost:8080/callback",
        'scope': "tickets:read users:read", #will vary based on your API call
        'expires_in': 86400,
        'refresh_token_expires_in': 604800,
}
url="https://{subdomain}.zendesk.com/oauth/tokens"
headers = {
    'content-type': 'application/json',
}
payload = json.dumps(data)

response = requests.request("POST", url, headers=headers, data=payload)
result=response.json()
access_token = result['access_token']
refresh_token = result['refresh_token']

#Using client credentials - No need of refresh token
data={
    'grant_type': 'client_credentials',
    'client_id': "XX", #name of your oauth client in Zendesk
    'client_secret': 'XX', #Secret value from your oauth client in Zendesk
    'scope': 'tickets:write, write, read', #will vary based on your API call
}
url="https://{subdomain}.zendesk.com/oauth/tokens"
headers = {
    'content-type': 'application/json',
}
payload = json.dumps(data)
response = requests.post(url, headers=headers, data=payload)
result=response.json()
tkn=result['access_token']