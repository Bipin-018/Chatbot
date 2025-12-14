class Pipeline:
    def __init__(self):
        pass
    def tokenize(self, raw_text):
        processed_text=self.clean_text(raw_text)
        tokens=processed_text.split()
        return tokens
    def clean_text(self,text):
        text= text.strip().lower()
        return text