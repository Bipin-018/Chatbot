from chatbot.conversation import Conversation
from chatbot.memory import Memory
from chatbot.nlp_pipeline import Pipeline

converse = Conversation()
memory = Memory()
pipeline = Pipeline()

def mainloop():
    while True:
        inp=input("Enter your input: ")
        if inp.lower() == "bye":
            break
        converse.converse(inp)
        print("Input recieved")
        outp=pipeline.process(inp)
        print(outp)

mainloop()