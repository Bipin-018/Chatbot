class Pipeline:
    Greet = ['hello', 'hi', 'greetings']
    Exit = ['goodbye', 'good bye', 'bye', 'exit']
    Ask_name = ['what is my name', 'say my name', 'who am i']
    Store_name = ['call me', 'my name is', 'i am']
    Ask_my_last = ['what did i say', 'what did i just say', 'my last message', 'repeat what i said']
    Reference_previous = ['tell me more', 'more about that', 'elaborate', 'go on', 'continue']
    Store_age = ['i am', 'my age is', "i'm"]
    Store_location = ['i live in', 'i am from', "i'm from", 'my location is']
    Ask_profile = ['what do you know about me', 'tell me about myself', 'what do you know']
    Ask_age = ['how old am i', 'what is my age', "what's my age"]
    Ask_location = ['where do i live', 'where am i from', 'what is my location']
    Ask_help = ['help', 'what can you do', 'commands', 'how do you work']
    Small_talk_how = ['how are you', 'how are you doing', "how's it going", 'whats up', "what's up"]
    Small_talk_thanks = ['thank you', 'thanks', 'thx']
    Small_talk_good = ['good', 'great', 'awesome', 'nice', 'cool']
    Small_talk_bad = ['bad', 'sad', 'not good', 'terrible', 'awful']
    priority = []

    def __init__(self):
        pass

    def tokenize(self, raw_text):
        processed_text = self.clean_text(raw_text)
        tokens = processed_text.split()
        return tokens

    def clean_text(self, text):
        text = text.strip().lower()
        return text

    def findintent(self, input_text):
        iphrase = self.clean_text(input_text)
        tokens = self.tokenize(iphrase)
        self.priority.clear()

        # Smart "i am" detection - context-aware
        if "i am" in iphrase:
            if any(char.isdigit() for char in iphrase):
                self.priority.append(94)  # Age
            else:
                self.priority.append(98)  # Name
        elif any(phrase in iphrase for phrase in ['call me', 'my name is']):
            self.priority.append(98)  # Name

        # Other age phrases
        if any(phrase in iphrase for phrase in ["my age is", "i'm"]) and any(char.isdigit() for char in iphrase):
            self.priority.append(94)

        if any(token in iphrase for token in self.Ask_name):
            self.priority.append(99)
        if any(token in tokens for token in self.Greet):
            self.priority.append(97)
        if any(token in tokens for token in self.Exit):
            self.priority.append(100)
        if any(token in iphrase for token in self.Ask_my_last):
            self.priority.append(96)
        if any(phrase in iphrase for phrase in self.Reference_previous):
            self.priority.append(95)
        if any(phrase in iphrase for phrase in self.Store_location):
            self.priority.append(93)
        if any(phrase in iphrase for phrase in self.Ask_profile):
            self.priority.append(91)
        if any(phrase in iphrase for phrase in self.Ask_age):
            self.priority.append(90)
        if any(phrase in iphrase for phrase in self.Ask_location):
            self.priority.append(89)
        if any(phrase in iphrase for phrase in self.Ask_help):
            self.priority.append(88)
        if any(phrase in iphrase for phrase in self.Small_talk_how):
            self.priority.append(87)
        if any(phrase in iphrase for phrase in self.Small_talk_thanks):
            self.priority.append(86)
        if any(phrase in iphrase for phrase in self.Small_talk_good):
            self.priority.append(85)
        if any(phrase in iphrase for phrase in self.Small_talk_bad):
            self.priority.append(84)

        self.priority.append(0)
        self.priority.sort()
        return self.priority[-1]

    def sep_name(self, input_text):
        text = self.clean_text(input_text)
        for phrase in self.Store_name:
            if phrase in text:
                name = text.replace(phrase, '').strip()
                return name
        return None

    def sep_age(self, input_text):
        text = self.clean_text(input_text)
        tokens = self.tokenize(text)
        for x in tokens:
            if x.isdigit():
                return x
        return None

    def sep_location(self, input_text):
        text = self.clean_text(input_text)
        for phrase in self.Store_location:
            if phrase in text:
                location = text.replace(phrase, '').strip()
                return location
        return None