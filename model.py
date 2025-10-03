from datetime import datetime

class Event:
    def __init__(self, event_id, date_str, title, text):
        self.id = event_id
        self.date = datetime.strptime(date_str, "%Y-%m-%d").date()
        self.title = title
        self.text = text

    def to_dict(self):
        return {
            "id": self.id,
            "date": self.date.isoformat(),
            "title": self.title,
            "text": self.text
        }
