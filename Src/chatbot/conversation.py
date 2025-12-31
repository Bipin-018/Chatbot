class Conversation:

    def __init__(self,memory,pipeline):
        self.memory = memory
        self.pipeline = pipeline
        self.state="normal"
    def process_input(self, input):
        intent = self.pipeline.findintent(input)
        if self.state == "normal":
            if intent == "Greet":
                self.state = "waiting_for_name"
                return "What's your name?"
            elif intent == "Exit":
                return "Exiting conversation"
            elif intent == "Ask_name":
                if self.memory.retrieve("name"):
                    return f"Your name is {self.memory.retrieve('name')}"
                else:
                    return "I apologise but the name is empty"
            elif intent == "Store_name":
                self.memory.store("name", self.pipeline.sep_name(input))
                return f"Got it. Your name is {self.memory.retrieve('name')}"
            elif intent =="Unknown":
                return "Response not recorded yet"
        elif self.state=="waiting_for_name":
            self.memory.store("name", input)
            self.state = "normal"
            return f"Hello there {input}."

