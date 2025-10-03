events = []
event_id_counter = 1

def get_next_id():
    global event_id_counter
    event_id = event_id_counter
    event_id_counter += 1
    return event_id
