# Calendar Event API

This is a basic educational project using Flask to manage calendar events.  
It allows you to create, view, update, and delete events via a simple REST API.

## Requirements

- Python 3
- Flask

Install Flask if needed:

pip install flask
Running the App
Start the server with:


python server.py
The API will be available at:


http://127.0.0.1:5000/api/v1/calendar


-----------------------------

How to Use the API
Create an Event
POST /api/v1/calendar
Body (raw text):


YYYY-MM-DD|title|text
Title: max 30 characters

Text: max 200 characters

Only one event allowed per date

Get All Events
GET /api/v1/calendar

Returns a list of all events.

Get One Event
GET /api/v1/calendar/<event_id>

Returns the event with the given ID.

Update an Event
PUT /api/v1/calendar/<event_id>
Body (raw text):


YYYY-MM-DD|title|text
Updates the event. Same rules as creation.

Delete an Event
DELETE /api/v1/calendar/<event_id>

Deletes the event with the given ID.