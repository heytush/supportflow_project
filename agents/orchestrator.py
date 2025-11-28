# agents/orchestrator.py
import pandas as pd
from .triage_model import load_model, train_and_save, predict
from .response_agent import generate_reply
from memory.memory_bank import MemoryBank
from tools.api_tools import TicketAPI

class Orchestrator:
    def __init__(self, triage_model=None, verbose=False):
        self.verbose = verbose
        self.pipe = triage_model or load_model()
        self.memory = MemoryBank('memory/memory_bank.json')
        self.api = TicketAPI()  # mock
        if self.pipe is None:
            self._trained = False
        else:
            self._trained = True

    def run_single(self, row):
        msg = str(row.get('message',''))
        cid = row.get('customer_id', 'C00000')
        # triage
        if not self._trained:
            label = 'general'
        else:
            label = predict(self.pipe, [msg])[0]
        # memory lookup
        notes = self.memory.get_customer_notes(cid) or ""
        # generate reply
        reply, explanation, confidence = generate_reply(msg, label, cid, notes)
        # decide escalate
        escalate = confidence < 0.45 or label == 'technical'
        # update ticket via API mock
        updated = self.api.update_ticket(row.get('ticket_id'), status='auto-drafted', reply=reply)
        # store memory (simple example)
        self.memory.append_customer_history(cid, {'ticket_id':row.get('ticket_id'),'label':label,'reply':reply})
        out = row.copy()
        out['predicted_label'] = label
        out['auto_reply'] = reply
        out['reply_confidence'] = confidence
        out['escalate'] = escalate
        return out

    def run_batch(self, df):
        if (not self._trained) and ('category' in df.columns):
            self.pipe = train_and_save(df, text_col='message', label_col='category')
            self._trained = True
        processed = []
        for _, r in df.iterrows():
            out = self.run_single(r)
            processed.append(out)
        processed_df = pd.DataFrame(processed)
        return {'processed_df': processed_df}
