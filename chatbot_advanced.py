print("Bot: Hello! What is your name?")
name = input("You: ")
print("Bot: Nice to meet you, " + name + "!")
import datetime 
import random



jokes = [
    "Why does the computer always ask you to verify if you are human? Because they are searching for their family",
    "Why do programmers prefer dark mode? Because light attracts bugs",
    "Why was the computer cold? It left its Windows open",
     "Why did the computer go to the doctor? It caught a virus ",
    "Why do Java developers wear glasses? Because they don't C# ",
    "Why did the smartphone need glasses? It lost its contacts ",
    "Why was the math book sad? It had too many problems ",
    "Why did the keyboard break up? It wasn't working out ",
    "Why did the Wi-Fi break up with the computer? There was no connection ",
    "Why did the developer go broke? Because he used up all his cache ",
    "Why did the computer show up at work late? It had a hard drive ",
    "Why was the computer so smart? It had a lot of memory ",
    "Why don't robots ever panic? Because they have nerves of steel ",
    "Why did the laptop go to school? To improve its processing skills ",
    "Why did the computer keep freezing? It left its Windows open "
] 

questions = [
    "Did you sleep well?",
    "how was the night?",
    "how is the day going?"

]

greetings = ["Hey there! "  + name + "!" ,
            "Hello! " + name + "!",
            "Hi! " + name + "!",
            "Yoo! "  + name + "!" , 
            "What's up " + name + "!" ]

unknown = [
    "I don't understand ",
    "Can you say that again?",
    "Hmm... I'm not sure about that",
    "I don't get what you are trying to say",
]

know = [
    "Yes I do, your name is " + name + "!",
    "Yeah, you are "+ name + ", right!",
    "Of course I do, you are called " + name + "!"
]

feel = [
    "I'm fine! Thanks for asking",
    "I'm good",
    "That's so sweet of you! I'm fine by the way",
    "I'm great, thanks for asking "
]

your_day =[
    "How is your day going?",
    "how's it hanging",
    "How is it going",
    "hope all is well"
]

positive= [
    "That's alright",
    "That's ohk!",
    "That's fine",
    "That's great"
]

gratitude = [
    "You are welcome",
    "You're welcome",
    "What are friends for 😌"
] 

date_questions=[
    "Is today special? ",
    "Is today your birthday?",
    "What's special about today?",
    "What's the special occasion ? "
]

time_questions = [
    "Are you running late?",
    "Are you late for something?",

]

while True:
    user = input("You: ").lower()

    if user in ["hello", "hey", "hi"]:
        print("Bot: ", random.choice(greetings) )

    elif user in ["do you remember me", "do you know me"]:
        print("Bot: ", random.choice(know))


    elif user in ["how are you", "how do you do", "how are you doing", "hope you are fine"]:
        print("Bot: ", random.choice(feel))
        print("Bot: " ,random.choice(your_day))

    
    elif "time" in user :
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: The time is " + current_time)
        print("Bot: ",random.choice(time_questions))

    elif user in ["no","not really","Naaa"]:
        print("Bot: okay!")      
    
    elif user in ["yes"]:
        print("Bot: That's nice! ")
        print("Bot: ",random.choice(questions))

    elif "date" in user:
        date = datetime.datetime.today().strftime("%Y-%m-%d")      
        print("Bot: Today's date is " + date)
        print("Bot: ",random.choice(date_questions))
        
    elif user in ["fine", "good", "great",]:
        print("Bot: ",random.choice(positive))
    
    elif "game" in user :
        print("Bot: ok! ")
        number = random.randint(1, 100)

        print("Bot: Welcome to the guessing game ")
        print("Bot: You have 10 chances to get it right")
        
        Max_attempts = 10
        count = 0  

        while count < Max_attempts:
            try:
                a = int(input("Bot:Enter a number between 1 and 100: "
                              "\n You: "))
            except:
                print("Please enter a valid number!")
                continue

            if a == number:
                print("Bot: Good job you guessed correctly")
                break 

            elif a > number :
                print("Bot: Too high guess again ") 
                count += 1 

            elif a < number :
                print("Bot: Too low  guess again") 
                count += 1 
                if count == Max_attempts :
                    print("Bot: Game over You have used up all your chances")
                
                    print(count)
                    break    

    elif user in ["not good", "bad",]:
        print("Bot: Sorry! Hope things turn around")
        print("Bot: Here is a joke to lift your spirit")
        print("Bot: ",random.choice(jokes))
        print("Bot: ",random.choice(questions))

    elif user in["awwn thanks","thanks soo much"]:
        print("Bot: ",random.choice(gratitude))

    elif "joke"in user :     
         print("Bot :", random.choice(jokes))
    elif user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: ", random.choice(unknown))