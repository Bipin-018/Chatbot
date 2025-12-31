class Pipeline:
    Greet = ['hello', 'hi', 'greetings']
    Exit = ['goodbye', 'good bye', 'bye', 'exit']
    Ask_name = ['what is my name' 'say my name''who am i']
    Store_name = ['call me''my name is''i am']
    def __init__(self):
        pass
    def tokenize(self, raw_text):
        processed_text=self.clean_text(raw_text)
        tokens=processed_text.split()
        return tokens
    def clean_text(self,text):
        text= text.strip().lower()
        return text
    def findintent(self, input_text):
        iphrase=self.clean_text(input_text)
        tokens=self.tokenize(iphrase)
        if any(token in iphrase for token in self.Store_name ):
            return "Store_name"
        elif any(token in iphrase for token in self.Ask_name ):
            return "Ask_name"
        elif any(token in tokens for token in self.Greet ):
            return "Greet"
        elif any(token in tokens for token in self.Exit ):
            return "Exit"
        else:
            return "Unknown"
    def sep_name(self, input_text):
        text=self.clean_text(input_text)

        for phrase in self.Store_name:
            if phrase in text:
                name= text.replace(phrase, '').strip()

        return name




