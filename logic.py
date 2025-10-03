from datetime import datetime
from model import Event
from db import events, get_next_id

def find_event(event_id):
    return next((e for e in events if e.id == event_id), None)

def event_exists_on_date(date_obj):
    return any(e.date == date_obj for e in events)

def validate_event_data(date_str, title, text):
    if len(title) > 30:
        return False, "Title too long"
    if len(text) > 200:
        return False, "Text too long"
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        return False, "Invalid date format"
    return True, None

def create_event(date_str, title, text):
    from datetime import datetime
    date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
    if event_exists_on_date(date_obj):
        return None, "An event already exists on this date"
    
    event = Event(get_next_id(), date_str, title, text)
    events.append(event)
    return event, None
