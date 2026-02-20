class SessionMemory:
    def __init__(self):
        self.last_intent = None
        self.last_query = None
        self.context = {}

    def update(self, intent: str, query: str):
        self.last_intent = intent
        self.last_query = query

    def get_last_intent(self):
        return self.last_intent


memory = SessionMemory()
