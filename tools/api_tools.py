# tools/api_tools.py
import time, json, os

class TicketAPI:
    def __init__(self, out='logs/ticket_api_calls.json'):
        self.out = out
        self.calls = []
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)

    def update_ticket(self, ticket_id, status=None, reply=None):
        call = {'ticket_id': ticket_id, 'status': status, 'reply': reply, 'ts': time.time()}
        self.calls.append(call)
        with open(self.out, 'w', encoding='utf-8') as f:
            json.dump(self.calls, f, indent=2)
        return True
