class Conversation:
    def __init__(self, memory, pipeline):
        self.memory = memory
        self.pipeline = pipeline
        self.state = "normal"

    def get_topic_response(self, topic):
        if topic is None:
            return "What would you like to know about?"
        elif topic == "name":
            responses = [
                "That's a nice name! Does it have any special meaning?",
                "Cool name! Is it a family name?",
                "I like that name! What's the story behind it?"
            ]
            import random
            return random.choice(responses)
        elif topic == "age":
            responses = [
                "That's a good age! What do you like to do in your free time?",
                "Nice! What are you passionate about?",
                "Cool! What hobbies do you have?"
            ]
            import random
            return random.choice(responses)
        elif topic == "location":
            responses = [
                "Nice place! How long have you lived there?",
                "Cool! What's it like there?",
                "Interesting! Do you like living there?"
            ]
            import random
            return random.choice(responses)
        else:
            return "I don't have more information about that topic yet."

    def process_input(self, input):
        intent = self.pipeline.findintent(input)
        self.memory.add_to_history("user", input)

        if self.state == "normal":
            if intent == 97:  # Greet
                if self.memory.retrieve("profile", "name"):
                    response = f"Hello {self.memory.retrieve('profile', 'name')}!"
                    self.memory.add_to_history("bot", response)
                    return response
                else:
                    self.state = "waiting_for_name"
                    response = "Hello! What's your name?"
                    self.memory.add_to_history("bot", response)
                    return response


            elif intent == 100:  # Exit
                self.state = "exit"
                self.memory.save_to_file()  # Save before exiting
                response = "Goodbye! Nice talking to you."
                self.memory.add_to_history("bot", response)
                return response

            elif intent == 99:  # Ask_name
                if self.memory.retrieve("profile", "name"):
                    response = f"Your name is {self.memory.retrieve('profile', 'name')}"
                    self.memory.add_to_history("bot", response)
                    return response
                else:
                    response = "I don't know your name yet. What is it?"
                    self.memory.add_to_history("bot", response)
                    return response

            elif intent == 98:  # Store_name
                name = self.pipeline.sep_name(input)
                if name:
                    self.memory.store("profile", "name", name)
                    self.memory.store("context", "current_topic", "name")
                    response = f"Got it! Your name is {name}."
                    self.memory.add_to_history("bot", response)
                    return response
                else:
                    response = "Sorry, I couldn't catch your name."
                    self.memory.add_to_history("bot", response)
                    return response

            elif intent == 96:  # Ask_my_last
                last_msg = self.memory.last_user_message()
                if last_msg:
                    response = f"You said: '{last_msg}'"
                    self.memory.add_to_history("bot", response)
                    return response
                else:
                    response = "This is your first message!"
                    self.memory.add_to_history("bot", response)
                    return response

            elif intent == 95:  # Reference_previous
                current_topic = self.memory.retrieve("context", "current_topic")
                response = self.get_topic_response(current_topic)
                self.memory.add_to_history("bot", response)
                return response

            elif intent == 94:  # Store_age
                age = self.pipeline.sep_age(input)
                if age:
                    self.memory.store("profile", "age", age)
                    self.memory.store("context", "current_topic", "age")
                    response = f"Got it! You're {age} years old."
                    self.memory.add_to_history("bot", response)
                    return response
                else:
                    response = "Sorry, I couldn't understand your age."
                    self.memory.add_to_history("bot", response)
                    return response

            elif intent == 93:  # Store_location
                location = self.pipeline.sep_location(input)
                if location:
                    self.memory.store("profile", "location", location)
                    self.memory.store("context", "current_topic", "location")
                    response = f"Nice! You're from {location}."
                    self.memory.add_to_history("bot", response)
                    return response
                else:
                    response = "Sorry, I couldn't catch your location."
                    self.memory.add_to_history("bot", response)
                    return response
            elif intent == 91:  # Ask_profile
                profile = self.memory.get_all_profiles()
                if profile:
                    parts = []
                    if 'name' in profile:
                        parts.append(f"Your name is {profile['name']}")
                    if 'age' in profile:
                        parts.append(f"you're {profile['age']} years old")
                    if 'location' in profile:
                        parts.append(f"you're from {profile['location']}")

                    response = ". ".join(parts) + "."
                    self.memory.add_to_history("bot", response)
                    return response
                else:
                    response = "I don't know anything about you yet!"
                    self.memory.add_to_history("bot", response)
                    return response
            elif intent == 90:  # Ask_age
                age = self.memory.retrieve("profile", "age")
                if age:
                    response = f"You're {age} years old."
                    self.memory.add_to_history("bot", response)
                    return response
                else:
                    response = "I don't know your age yet. How old are you?"
                    self.memory.add_to_history("bot", response)
                    return response

            elif intent == 89:  # Ask_location
                location = self.memory.retrieve("profile", "location")
                if location:
                    response = f"You're from {location}."
                    self.memory.add_to_history("bot", response)
                    return response
                else:
                    response = "I don't know where you're from. Where do you live?"
                    self.memory.add_to_history("bot", response)
                    return response
            elif intent == 88:  # Ask_help
                response = """Here's what I can do:

            - Say 'hello' or 'hi' to greet me
            - Tell me 'my name is [name]' to introduce yourself
            - Say 'I am [age]' to tell me your age
            - Say 'I live in [location]' to tell me where you're from
            - Ask 'what is my name/age/location?' to recall info
            - Ask 'what do you know about me?' to see your profile
            - Say 'tell me more' after sharing something
            - Ask 'what did I say?' to recall your last message
            - Say 'bye' or 'exit' to end our chat
            - Say 'help' anytime to see this message again

            Try asking me something!"""
                self.memory.add_to_history("bot", response)
                return response
            elif intent == 87:  # Small_talk_how
                import random
                responses = [
                    "I'm doing great, thanks for asking! How about you?",
                    "I'm good! Just here chatting with you. How are you?",
                    "Doing well! What's on your mind today?",
                    "Pretty good! What about you?"
                ]
                response = random.choice(responses)
                self.memory.add_to_history("bot", response)
                return response

            elif intent == 86:  # Small_talk_thanks
                import random
                responses = [
                    "You're welcome!",
                    "No problem!",
                    "Happy to help!",
                    "Anytime!"
                ]
                response = random.choice(responses)
                self.memory.add_to_history("bot", response)
                return response

            elif intent == 85:  # Small_talk_good
                import random
                responses = [
                    "That's great to hear!",
                    "Awesome!",
                    "Glad things are good!",
                    "Nice! That's wonderful."
                ]
                response = random.choice(responses)
                self.memory.add_to_history("bot", response)
                return response

            elif intent == 84:  # Small_talk_bad
                import random
                responses = [
                    "I'm sorry to hear that. Want to talk about it?",
                    "That's tough. I'm here if you need to chat.",
                    "Sorry things aren't great. Anything I can help with?",
                    "Hope things get better soon!"
                ]
                response = random.choice(responses)
                self.memory.add_to_history("bot", response)
                return response
            elif intent == 0:  # Unknown
                response = "I'm not sure how to respond to that yet."
                self.memory.add_to_history("bot", response)
                return response

        elif self.state == "waiting_for_name":
            self.memory.store("profile", "name", input)
            self.memory.store("context", "current_topic", "name")
            self.state = "normal"
            response = f"Hello there {input}!"
            self.memory.add_to_history("bot", response)
            return response

        elif self.state == "exit":
            exit(0)