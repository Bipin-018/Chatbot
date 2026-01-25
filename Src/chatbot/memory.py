import json
class Memory:
    def __init__(self):
        self.profile ={}
        self.history = []
        self.preferences = {}
        self.context= {}
        self.max_history_size=20
    def store(self, category, key, value):
        match category:
            case "profile":
                self.profile[key] = value
            case "history":
                self.history.append(value)
            case "preferences":
                self.preferences[key] = value
            case "context":
                self.context[key] = value
            case _:
                print("Error: Invalid category")
    def retrieve(self,category, key):
        match category:
            case "profile":
                return self.profile.get(key)
            case "preferences":
                return self.preferences.get(key)
            case "context":
                return self.context.get(key)
            case _:
                print("Error: Invalid category")
    def add_to_history(self, role , message):
            if(len(self.history) >= self.max_history_size):
                self.history.pop(0)
            self.history.append({"role":role,"message":message})
    def get_recent_history(self,n=None):
        if(n is None):
            return self.history
        else:
            return self.history[-n:]
    def get_preferences(self):
        return self.preferences
    def clear_context(self):
        self.context.clear()
    def get_all_profiles(self):
        return self.profile

    def last_user_message(self):
        found_current = False
        for msg in reversed(self.history):

            if msg["role"] == "user":
                if not found_current:
                    found_current = True
                    continue
                else:
                    return msg["message"]
        return None
    def last_bot_message(self):
        found_current = False
        for msg in reversed(self.history):
            if msg["role"] == "bot":
                if not found_current:
                    found_current = True
                    continue
                else:
                    return msg["message"]
        return None

    def save_to_file(self, filename="chatbot_memory.json"):
        data = {
            "profile": self.profile,
            "preferences": self.preferences,
            "context": self.context
        }
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)

    def load_from_file(self, filename="chatbot_memory.json"):
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                self.profile = data.get("profile", {})
                self.preferences = data.get("preferences", {})
                self.context = data.get("context", {})
            return True
        except FileNotFoundError:
            return False