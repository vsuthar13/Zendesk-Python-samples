import json
import requests

#Create single ticket

new_ticket_url='https://{subdomain}.zendesk.com/api/v2/tickets.json'
headers = {
    'Authorization': f'Bearer {token}', #Get token from the access token script
    'Content-Type': 'application/json'
}
new_ticket_data={
    'ticket': {
        'subject': 'New ticket via python',
        'comment': {
            'body': 'This is a test ticket created via python',
            'public': True #Keep it as False if you want this to be an internal comment instead of a public one
        }
    }
}

new_payload=json.dumps(new_ticket_data)
new_ticket_response = requests.post(url=new_ticket_url, data=new_payload, headers=headers)

print(new_ticket_response.json())