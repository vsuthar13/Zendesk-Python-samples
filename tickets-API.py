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

#bulk create tickets
bulk_ticket_url='https://{subdomain}.zendesk.com/api/v2/imports/tickets/create_many?archive_immediately=False'



payload={
    "tickets": [
        {
            "assignee_id": XX, #You can get assignee id for your own user by going to manage profile, the number at the end in the URL will be the user's id - https://{subdomain}.zendesk.com/admin/staff/XX
            #OR by making API call to url - 'https://{subdomain}.zendesk.com/api/v2/users/search.json?query=email:{email_of_the_agent}
            "comments": [
                {
                    "author_id": XX,
                    "created_at": "2009-06-25T10:15:18Z",
                    "value": "This is a comment"
                },
                {
                    "author_id": XX,
                    "public": False,
                    "value": "This is a private comment"
                }
            ],
            "description": "A description",
            "requester_id": XX,
            "subject": "Help",
        },
        {
            "assignee_id": XX,
            "comments": [
                {
                    "author_id": XX,
                    "created_at": "2009-06-25T10:15:18Z",
                    "value": "This is a comment"
                },
                {
                    "author_id": XX,
                    "public": False,
                    "value": "This is a private comment"
                }
            ],
            "description": "A description",
            "requester_id": XX,
            "subject": "Missing Item",
        }
    ]
}
