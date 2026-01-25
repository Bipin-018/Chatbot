from Src.chatbot.conversation import Conversation
from Src.chatbot.memory import Memory
from Src.chatbot.nlp_pipeline import Pipeline


memory = Memory()
pipeline = Pipeline()
converse = Conversation(memory,pipeline)
memory.load_from_file()  # Load saved memory on startup
def mainloop():
    count=-1
    while True:
        count=count+1
        printresponse(count)


def printresponse(count):
    if(count==0):
        user_input=input("Hello there. ")
        outp = converse.process_input(user_input)
        print(outp)
    else:
        user_input = input(" ")
        outp = converse.process_input(user_input)
        print(outp)
mainloop()
