from conversation import Conversation
from memory import Memory
from nlp_pipeline import Pipeline


memory = Memory()
pipeline = Pipeline()
converse = Conversation(memory,pipeline)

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
