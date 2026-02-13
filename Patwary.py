import nltk 
from nltk.chat.util import Chat, reflections

reflections = {
    "i am" : " you are",
    "i was" : "you were",
    "i" : "you",
    "I'm" : "you are",
    "i'd" : "you would",
    "i've" : "you have",
    "i will" : "you will",  
    "my" : "your",
    "you are" : "I am" ,
    "you were" : "I was",
    "you've" : "I have",
    "you'll " : "I will",      
    "your":"my",
    "yours": "mine",
    "you":"me",
    "me":"you"
}
pairs = [
    [
        r"my name is (.*)",
        ["Hello %1, How are you today ?",]
    ],
    [
        r"hi|hey|hello",
        ["Hello", "Hey there",]
    ],
    [
        r"what is your name ?",
        ["I am a bot created by Mirza Abbas. you can call me Nasiruddin Patwary ",]
    ],
    [
        r"how are you ?",
        ["I'm doing goodnHow about you ?",]
    ],
    [
        r"I am fine",
        ["Great to hear that, How can I help you?",]
    ],
    [
        r"quit",
        ["Bye take care. See you soon :)", "It was nice talking to you. see you soon :)"]
    ],

]

def chat():
    print("Hi! I am Nasiruddin Patwary created by Mirza Abbas for your service")
    chat = Chat(pairs,reflections)
    chat.converse()
if __name__=="__main__": 
     chat()
   
