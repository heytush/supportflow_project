# memory/memory_bank.py
import json
import os

class MemoryBank:
    def __init__(self, path='memory_bank.json'):
        self.path = path
        self._load()

    def _load(self):
        if os.path.exists(self.path):
            with open(self.path, 'r', encoding='utf-8') as f:
                try:
                    self.store = json.load(f)
                except Exception:
                    self.store = {}
        else:
            self.store = {}

    def _save(self):
        os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(self.store, f, indent=2)

    def append_customer_history(self, customer_id, record):
        self.store.setdefault(customer_id, []).append(record)
        self._save()

    def get_customer_notes(self, customer_id):
        recs = self.store.get(customer_id, [])
        notes = " | ".join([r.get('reply','') for r in recs[-3:]])
        return notes
