class Conversation:
    def __init__(self,memory,pipeline):
        self.memory = memory
        self.pipeline = pipeline
        self.state="normal"
    def process_input(self, input):
        greetings = {"hi", "hello", "hey"}
        exitcode={"exit","bye"}
        if self.state == "normal":
            process_input=self.pipeline.tokenize(input)
            if any(token in greetings for token in process_input):
                self.state="store_name"
                return("Hello there.What's your name?")
            elif any(token in exitcode for token in process_input):
                 self.memory.store("last_response",input)
                 return("Exiting conversation")
            else:
                 return("Response not recorded yet")
        else:
            self.memory.store("name",input)
            self.state="normal"
            return f"Hello there {input}."
