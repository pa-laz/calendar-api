from flask import Blueprint, request, jsonify
from logic import create_event, find_event, validate_event_data, events

calendar_api = Blueprint('calendar_api', __name__)

@calendar_api.route('/api/v1/calendar', methods=['POST'])
def add_event():
    data = request.data.decode('utf-8')
    try:
        date_str, title, text = data.strip().split('|')
    except ValueError:
        return jsonify({'error': 'Format must be YYYY-MM-DD|title|text'}), 400

    valid, error = validate_event_data(date_str, title, text)
    if not valid:
        return jsonify({'error': error}), 400

    event, err = create_event(date_str, title, text)
    if err:
        return jsonify({'error': err}), 400

    return jsonify({'status': 'created', 'event': event.to_dict()}), 201

@calendar_api.route('/api/v1/calendar', methods=['GET'])
def get_all_events():
    return jsonify([e.to_dict() for e in events])

@calendar_api.route('/api/v1/calendar/<int:event_id>', methods=['GET'])
def get_event(event_id):
    event = find_event(event_id)
    if event:
        return jsonify(event.to_dict())
    return jsonify({'error': 'Event not found'}), 404

@calendar_api.route('/api/v1/calendar/<int:event_id>', methods=['PUT'])
def update_event(event_id):
    from datetime import datetime
    data = request.data.decode('utf-8')
    try:
        date_str, title, text = data.strip().split('|')
        date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return jsonify({'error': 'Invalid format'}), 400

    from db import events
    event = find_event(event_id)
    if not event:
        return jsonify({'error': 'Event not found'}), 404

    if len(title) > 30:
        return jsonify({'error': 'Title too long'}), 400
    if len(text) > 200:
        return jsonify({'error': 'Text too long'}), 400
    if any(e.date == date_obj and e.id != event_id for e in events):
        return jsonify({'error': 'Another event exists on this date'}), 400

    event.date = date_obj
    event.title = title
    event.text = text
    return jsonify({'status': 'updated', 'event': event.to_dict()})

@calendar_api.route('/api/v1/calendar/<int:event_id>', methods=['DELETE'])
def delete_event(event_id):
    from db import events
    event = find_event(event_id)
    if not event:
        return jsonify({'error': 'Event not found'}), 404
    events.remove(event)
    return jsonify({'status': 'deleted'})
