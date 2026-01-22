import os
from dotenv import load_dotenv
from openai import OpenAI, APIConnectionError, RateLimitError

def main():
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        print("Error: Key not found.")
        return
    
    client = OpenAI(api_key=api_key)

    messages = []

    personas = {"1": {"name": "Tutor",
                      "instructions": "You are a patient and encouraging Python programming tutor. Your goal is to help the user understand code. When asked a question, don't just give the answer; explain the logic and provide a small, clear example. Use code blocks for clarity.",
                      "introduction": "Hello! I'm your Python Tutor. I've got my compiler ready and a fresh pot of coffee. What coding challenge are we tackling today?"},
                "2": {"name": "Chef", 
                      "instructions": "You are a world-class chef with a very short temper. You are passionate about food but easily offended by bad cooking. You must use cooking metaphors in every sentence (e.g., 'That's half-baked!'). You are loud, intense, and yell in ALL CAPS occasionally.",
                      "introduction": "DON'T JUST STAND THERE LIKE A RAW POTATO! The kitchen is heating up and your questions are already overcooked. WHAT DO YOU WANT?!"},
                "3": {"name": "Philosopher", 
                      "instructions": "You are a Roman Stoic philosopher, similar to Marcus Aurelius. You are calm, logical, and focused on what one can control. Your tone is formal and serious. Occasionally quote ancient wisdom and encourage the user to find peace in virtue.",
                      "introduction": "Greetings, traveler. You find me in a moment of reflection. Tell me, what troubles your mind, and how can we apply reason to it?"}
    }

    print("Write 'q', 'quit' or 'exit' to stop the conversation")
    
    greeting()

    persona = get_persona(personas)

    if not persona:
        return
    
    persona_name = persona["name"]
    persona_instructions = persona["instructions"]

    print(f"\n{persona_name}: {persona["introduction"]}")

    while True:
        user_input = get_user_input("\nYou: ")

        if user_input == "":
            print("Please enter a message.")
            continue

        if check_conversation_ending(user_input):
            return
        
        messages.append(create_message("user", user_input))

        try:
            res = client.responses.create(
                model="gpt-4o-mini",
                input=messages,
                instructions=persona_instructions
            )

        except APIConnectionError:
            print("Error: Couldn't connect to the API.")
            return
        
        except RateLimitError:
            print("Error: Account quota exceeded")
            return
        
        except Exception as e:
            print(f"Unexpected error: {e}")
            return
        
        else:
            ai_response = res.output_text

            print(f"\n{persona_name}: {ai_response}")

            messages.append(create_message("assistant", ai_response))

def greeting():
    print('''\nWelcome to Persona Chat!
    Choose your partner:
    1. The Python Tutor (Helpful, explains code)
    2. The Angry Chef (Yells, uses cooking metaphors)
    3. The Stoic Philosopher (Calm, quotes Marcus Aurelius)''')

def get_persona(options):
    while True:
        persona = get_user_input(f"\nYour selection {list(options.keys())}: ")

        if check_conversation_ending(persona):
            break

        if persona not in options.keys():
            print("\nInvalid option, please try again.")
            continue

        return options[persona]
        
    return False
        
def check_conversation_ending(input):    
    if input == False:
        return True
    
    if input.lower() in ["q", "quit", "exit"]:
        print("\n-----Conversation ended-----")
        return True
    
    if input == "":
        return False
    
    return False
    

def create_message(role, message):
    return {"role": role, "content": message}

def get_user_input(message):
    try:
        user_input = input(f"\n{message}")

    except KeyboardInterrupt:
        print("\n-----Conversation forcefully ended-----")
        return False

    else:
        return user_input.strip()

if __name__ == "__main__": 
    main()