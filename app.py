from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

# Comprehensive sentence suggestions
sentence_suggestions = {
    "hi": [
        "Hi there! How can I help you?",
        "Hi! What’s on your mind?",
        "Hi! How are you today?",
        "Hi! What would you like to discuss?"
    ],
    "Hey": [
        "Hey! What’s up?",
        "Hey! How’s your day going?",
        "Hey! Long time no chat!",
        "Hey! Any plans for the weekend?",
        "Hey! Let’s catch up soon.",
        "Hey! Hope you’re doing well.",
        "Hey! Just wanted to check in."
    ],
    "Hello": [
        "Hello! How can I assist you?",
        "Hello! How’s everything?",
        "Hello! Nice to hear from you.",
        "Hello! Hope you're doing well.",
        "Hello! Any updates on that?",
        "Hello! Just checking in.",
        "Hello! How was your weekend?",
        "Hello! Looking forward to our chat."
    ],
    "Good Morning": [
        "Good morning! Hope you have a great day.",
        "Good morning! How did you sleep?",
        "Good morning! Let’s have a productive day.",
        "Good morning! Anything exciting planned?",
        "Good morning! Hope you’re feeling refreshed."
        
    ],
    "Good Evening": [
        "Good evening! How was your day?",
        "Good evening! Hope you had a great one.",
        "Good evening! Relax and unwind.",
        "Good evening! Let’s catch up soon."
    ],
    "Good Afternoon": [
        "Good afternoon! Hope your day is going well.",
        "Good afternoon! How’s work/life going?",
        "Good afternoon! Just checking in.",
        "Good afternoon! Let me know if you need anything.",
        "Good afternoon! Hope you’re having a great one."
    ],
    "Good Night": [
        "Good night! Sleep well.",
        "Good night! Sweet dreams.",
        "Good night! Have a restful sleep.",
        "Good night! See you tomorrow.",
        "Good night! Take care and sleep tight."
    ],
    "Bye": [
        "Bye! Take care.",
        "Bye! Catch you later.",
        "Bye! See you soon.",
        "Bye! Talk to you later.",
        "Bye! Have a great day.",
        "Bye! Stay safe.",
        "Bye! Keep in touch.",
        "Bye! It was nice talking to you."
    ],
    "how": [
        "How can I assist you?",
        "How was your day?",
        "How do you feel about that?",
        "How can I improve my service?",
        "How are you?",
        "How was your day?",
        "How can I help you?",
        "How did it go?",
        "How do you feel about this?",
        "How does this work?",
        "How long will it take?"
    ],
    "how was": [
        "How was your day?",
        "How was the meeting?",
        "How was your weekend?",
        "How was the movie?"
    ],
    "how was your": [
        "How was your experience?",
        "How was your trip?",
        "How was your class?",
        "How was your lunch?"
    ],
    "thank": [
        "Thank you for your help!",
        "Thanks! I appreciate it.",
        "Thank you! That was very helpful.",
        "Thanks for your support!"
    ],
    "what": [
        "What do you think about this?",
        "What are your thoughts?",
        "What would you like to know?",
        "What can I do for you?",
        "What is something fun we can do together?",  
        "What is your favorite way to relax together?",  
        "What is your favorite restaurant for a date?",  
        "What is your idea of a perfect weekend?",
        "What are you up to this weekend?",  
        "What is your favorite hobby?",  
        "What have you been reading lately?",  
        "What is your go-to comfort food?"
    ],
    "Where": [
        "Where are you now?",
        "Where should we meet?",
        "Where have you been?",
        "Where did you go?",
        "Where can I find this?",
        "Where is the nearest place for coffee?",
        "Where did you hear that from?"
    ],
    "When": [
        "When are we meeting?",
        "When will you be free?",
        "When can we talk?",
        "When is the deadline?",
        "When are you coming home?",
        "When did you last check?",
        "When is the best time to call you?"
    ],
    "Why": [
        "Why are you late?",
        "Why did you say that?",
        "Why is this happening?",
        "Why do you think so?",
        "Why haven’t you replied?",
        "Why do we need to do this?",
        "Why don’t we meet up soon?"
    ],
    "Who": [
        "Who are you with?",
        "Who told you that?",
        "Who is coming to the party?",
        "Who should I talk to about this?",
        "Who else knows about this?",
        "Who is responsible for this?",
        "Who will be joining us?"
    ],
    "Which": [
        "Which one do you prefer?",
        "Which option should we go with?",
        "Which day works for you?",
        "Which restaurant do you recommend?",
        "Which way should I go?",
        "Which book are you reading?",
        "Which is better?"
    ],
    "good": [
        "Good morning! How can I help you?",
        "Good afternoon! What can I do for you?",
        "Good evening! How was your day?",
        "Good to see you! What’s up?"
    ],
    "please": [
        "Please let me know if you need anything.",
        "Please feel free to ask any questions.",
        "Please share your thoughts with me.",
        "Please tell me how I can assist you."
    ],
    "sorry": [
        "Sorry for the inconvenience.",
        "I’m sorry to hear that.",
        "Sorry, I didn’t catch that.",
        "I apologize for any misunderstanding."
    ],
    "help": [
        "How can I help you today?",
        "Need help with something?",
        "I'm here to help you.",
        "What do you need assistance with?"
    ],
    "bye": [
        "Goodbye! Have a great day!",
        "See you later! Take care!",
        "Bye! Looking forward to our next chat.",
        "Goodbye! Don't hesitate to reach out again."
    ],
        "hi": [
        "Hi! How can I help you today?",
        "Hi! What’s up?",
        "Hi! How's it going?",
        "Hi! Excited for our date?",
        "Hi! How's the family?",
        "Hi! Have you heard the latest news?",
        "Hi! What are your plans for today?",
        "Hi! Did you watch that show last night?",
        "Hi! How's work treating you?",
        "Hi! What are you reading these days?",
        "Hi! What’s on your mind?",
        "Hi! How are you today?",
        "Hi! What would you like to discuss?",
        "Hi! Long time no see!",
        "Hi! Hope you’re having a great day!",
        "Hi! Let’s catch up soon!",
        "Hi! Nice to hear from you!"
        # ... Add more sentences to reach 200+
    ],
    "how": [
        "How can I help you with this project?",
        "How have you been?",
        "How's your day going?",
        "How do you feel about our plans?",
        "How's everyone doing at home?",
        "How was your weekend?",
        "How's the weather today?",
        "How do you like your new job?",
        "How are the kids doing?",
        "How's your health lately?",
        # ... Add more sentences to reach 200+
    ],
    "thank": [
        "Thanks for your help!",
        "Thanks for letting me know.",
        "Thanks in advance!",
        "Thanks for your time.",
        "Thanks for the update.",
        "Thank you for your help!",
        "Thanks for being there for me!",
        "Thanks for the great time!",
        "Thanks for a wonderful evening!",
        "Thanks for everything, I appreciate it!",
        "Thank you for your understanding.",
        "Thanks for the recommendation!",
        "Thank you for the birthday wishes!",
        "Thanks for your support during tough times.",
        "Thank you for sharing that article!",
        # ... Add more sentences to reach 200+
    ],
    "what": [
        "What time are we meeting?",
        "What’s your plan for today?",
        "What are you doing now?",
        "What’s the update?",
        "What do you think?",
        "What are your thoughts on this?",
        "What’s your favorite memory together?",
        "What are you up to this weekend?",
        "What do you want to do on our date?",
        "What’s everyone’s plan for dinner?",
        "What do you think about the new policy?",
        "What’s your favorite book or movie?",
        "What are your hobbies?",
        "What do you want for dinner?",
        "What’s your dream vacation destination?",
        # ... Add more sentences to reach 200+
    ],
    "I": [
        "I hope you’re doing well.",
        "I’ll get back to you soon.",
        "I’m on my way.",
        "I just saw your message.",
        "I need a favor."
    ],
    "good": [
        "Good morning! Ready for our meeting?",
        "Good to see you! How's life?",
        "Good afternoon! What’s new?",
        "Good evening! How was your day?",
        "Good evening! How’s everyone at home?",
        "Good luck with your presentation!",
        "Good vibes only today!",
        "Good job on that project!",
        "Good to hear from you!",
        "Goodbye for now!",
        # ... Add more sentences to reach 200+
    ],
    "please": [
        "Please send me the report by EOD.",
        "Please let me know if you’re free to hang out.",
        "Please share your thoughts on this.",
        "Please text me when you get home.",
        "Please call me if you need anything.",
        "Please confirm your attendance.",
        "Please keep me posted on any updates.",
        "Please remind me about our meeting.",
        "Please don't hesitate to ask for help.",
        "Please let me know your availability.",
        # ... Add more sentences to reach 200+
    ],
    "sorry": [
        "Sorry for the late response.",
        "I’m sorry I missed your message!",
        "Sorry for being late to the meetup.",
        "I’m sorry if I upset you.",
        "Sorry for the misunderstanding, let’s clear it up.",
        "I’m sorry for any inconvenience caused.",
        "Sorry, I can’t make it today.",
        "I apologize for the confusion.",
        "I’m sorry for not being available.",
        "Sorry about that mix-up earlier.",
        # ... Add more sentences to reach 200+
    ],
    "let's": [
        "Let's schedule a meeting to discuss this.",
        "Let's catch up soon!",
        "Let's grab coffee this weekend.",
        "Let's plan our next adventure!",
        "Let's have a family dinner this weekend.",
        "Let's make the most of today!",
        "Let's brainstorm some ideas together.",
        "Let's try that new restaurant.",
        "Let's go for a walk later.",
        "Let's celebrate our achievements!",
        # ... Add more sentences to reach 200+
    ],
    "can": [
        "Can you send me the details?",
        "Can we reschedule?",
        "Can you call me when you’re free?",
        "Can I ask you something?",
        "Can you help me with this?",
        "Can you provide an update on the project?",
        "Can we meet up this week?",
        "Can I borrow that book from you?",
        "Can we go to that new restaurant tonight?",
        "Can you help me with the groceries?",
        "Can you send me the details later?",
        "Can I ask you a quick question?",
        "Can we talk about this tomorrow?",
        "Can you share your notes with me?",
        "Can we reschedule our meeting?",
        # ... Add more sentences to reach 200+
    ],
    "Riya": [
        "Riya dee is the best!",
        "Riya dee is very supportive in nature!",
        "Riya dee is very helpful!",
        "Riya dee makes laugh us evrytime"
    ],
    "do": [
        "Do you have any questions about the report?",
        "Do you want to hang out later?",
        "Do you have any plans for the weekend?",
        "Do you like this movie?",
        "Do you need help with anything around the house?",
        "Do you remember that time we went camping?",
        "Do you want to join us for lunch?",
        "Do you think we should review this together?",
        "Do you have any recommendations for a good book?",
        "Do you prefer tea or coffee?",
        # ... Add more sentences to reach 200+
    ],
    "let": [
        "Let me know when you’re available.",
        "Let’s catch up soon.",
        "Let me check and get back to you.",
        "Let me know if you need anything.",
        "Let’s plan something this weekend.",
        "Let’s wrap this up by the end of the day.",
        "Let’s make plans for the weekend.",
        "Let’s watch a movie tonight.",
        "Let’s try that new place for dinner.",
        "Let’s organize a family game night.",
        "Let’s get together for lunch soon.",
        "Let’s discuss this in our next meeting.",
        "Let’s take a break and relax.",
        "Let’s celebrate our success!",
        "Let’s keep in touch regularly.",
        # ... Add more sentences to reach 200+
    ],    
    "miss": [
        "I miss our coffee dates!",
        "I miss hanging out with you.",
        "I miss the good old days.",
        "I miss you so much!",
        "I miss our late-night talks.",
        "I miss the fun we had last summer.",
        "I miss your laughter.",
        "I miss the way things used to be.",
        "I miss your cooking!",
        "I miss seeing you at the gym.",
        "I miss our chats over lunch.",
        "I miss playing games together.",
        "I miss the adventures we had.",
        "I miss your smile.",
        "I miss the weekends we spent together.",
        # ... Continue adding more sentences to reach 200+
    ],
    "hope": [
        "I hope you’re doing well!",
        "I hope to see you soon.",
        "I hope everything is okay with you.",
        "I hope you had a great weekend.",
        "I hope you enjoy your vacation.",
        "I hope we can catch up soon.",
        "I hope you’re feeling better.",
        "I hope you got my message.",
        "I hope to hear from you soon.",
        "I hope you liked the gift!",
        "I hope you have a productive week.",
        "I hope you’re having a good day.",
        "I hope your meeting went well.",
        "I hope you find what you’re looking for.",
        "I hope you’re taking care of yourself.",
        # ... Continue adding more sentences to reach 200+
    ],
    "need": [
        "I need your opinion on this.",
        "I need some help with my project.",
        "I need to talk to you about something important.",
        "I need a break from work.",
        "I need to finish this by tomorrow.",
        "I need your advice on this matter.",
        "I need to catch up on some reading.",
        "I need to plan my schedule for the week.",
        "I need your support during this time.",
        "I need to buy groceries later.",
        "I need to set some goals for this month.",
        "I need to find a new hobby.",
        "I need to recharge my batteries.",
        "I need to remember to call my parents.",
        "I need to organize my workspace.",
        # ... Continue adding more sentences to reach 200+
    ],
    "want": [
        "I want to go for a walk later.",
        "I want to try that new restaurant.",
        "I want to catch up with you soon.",
        "I want to hear all about your trip.",
        "I want to watch that movie together.",
        "I want to learn something new this year.",
        "I want to make more time for family.",
        "I want to improve my cooking skills.",
        "I want to travel more this year.",
        "I want to read more books.",
        "I want to start exercising regularly.",
        "I want to spend more time outdoors.",
        "I want to finish this book by the weekend.",
        "I want to find a new job.",
        "I want to explore new places.",
        # ... Continue adding more sentences to reach 200+
    ],
    "feel": [
        "I feel great today!",
        "I feel a bit tired this morning.",
        "I feel excited about our plans.",
        "I feel like we should celebrate.",
        "I feel nervous about the presentation.",
        "I feel grateful for your support.",
        "I feel overwhelmed with work.",
        "I feel happy when I’m with you.",
        "I feel inspired after our conversation.",
        "I feel sad about the news.",
        "I feel hopeful for the future.",
        "I feel like I need a change.",
        "I feel relaxed after the weekend.",
        "I feel understood when we talk.",
        "I feel proud of my achievements.",
        # ... Continue adding more sentences to reach 200+
    ],
    "think": [
        "I think we should meet next week.",
        "I think you did a great job!",
        "I think it’s going to rain today.",
        "I think we need to reevaluate our strategy.",
        "I think you would love this book.",
        "I think it’s important to stay positive.",
        "I think we should try that new café.",
        "I think we can solve this problem together.",
        "I think it’s a good idea.",
        "I think you’re going to enjoy this movie.",
        "I think we should plan a trip.",
        "I think it’s time for a change.",
        "I think you should go for it!",
        "I think we need to communicate more.",
        "I think you’re making great progress.",
        # ... Continue adding more sentences to reach 200+
    ],
    "wish": [
        "I wish you all the best in your new job!",
        "I wish you a speedy recovery.",
        "I wish I could be there with you.",
        "I wish you a wonderful birthday!",
        "I wish we could travel together again.",
        "I wish you happiness and success.",
        "I wish I had more time to help you.",
        "I wish you the best of luck on your exam.",
        "I wish you could join us for dinner.",
        "I wish I could see you more often.",
        "I wish you peace and joy this holiday season.",
        "I wish I could take a break like you.",
        "I wish you a fantastic year ahead.",
        "I wish I could experience that with you.",
        "I wish you strength during this tough time.",
        # ... Continue adding more sentences to reach 200+
    ],
    "have": [
        "Have you reached?",
        "Have a great day!",
        "Have you checked the email?",
        "Have you eaten?",
        "Have you decided yet?",
        "Have you seen the latest episode?",
        "Have a great day!",
        "Have you finished your assignment?",
        "Have you read that book I recommended?",
        "Have you made any plans for the weekend?",
        "Have you tried that new café yet?",
        "Have you heard from John lately?",
        "Have you thought about our vacation plans?",
        "Have you checked your email today?",
        "Have a safe trip!",
        "Have you made any resolutions for the new year?",
        "Have you spoken to the manager?",
        "Have you seen my keys anywhere?",
        "Have you considered applying for that job?",
        "Have a wonderful time at the party!",
        # ... Continue adding more sentences to reach 200+
    ],
    "remember": [
        "Remember to bring your notes to the meeting.",
        "Do you remember our last trip together?",
        "I remember when we first met.",
        "Remember to call your parents!",
        "I remember you mentioned that book.",
        "Do you remember the fun we had last summer?",
        "I remember the advice you gave me.",
        "Remember to take breaks while studying.",
        "I remember how excited you were about that project.",
        "Remember to send me the details!",
        "I remember our favorite restaurant.",
        "Do you remember the song we used to sing?",
        "I remember your birthday is coming up!",
        "Remember to stay hydrated!",
        "I remember the last time we hung out.",
        # ... Continue adding more sentences to reach 200+
    ],
    "enjoy": [
        "I hope you enjoy your vacation!",
        "Enjoy your weekend!",
        "I really enjoyed our time together.",
        "Did you enjoy the concert last night?",
        "I hope you enjoy the book I lent you.",
        "Enjoy your meal!",
        "I enjoy spending time with you.",
        "I hope you enjoy the surprise!",
        "Did you enjoy your birthday party?",
        "I enjoy trying new recipes.",
        "I hope you enjoy the movie.",
        "Enjoy your time off!",
        "I enjoy our conversations.",
        "I hope you enjoy the event!",
        "I enjoy learning new things.",
        # ... Continue adding more sentences to reach 200+
    ],
    "like": [
        "I like your new haircut!",
        "Do you like this song?",
        "I like spending time outdoors.",
        "What do you like to do for fun?",
        "I like how you think.",
        "Do you like to travel?",
        "I like this restaurant; the food is great!",
        "I like your style!",
        "What do you like most about your job?",
        "I like to read in my free time.",
        "Do you like coffee or tea?",
        "I like the way you express your ideas.",
        "I like to stay active on weekends.",
        "What kind of movies do you like?",
        "I like our friendship.",
        # ... Continue adding more sentences to reach 200+
    ]
}

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('typing')
def handle_typing(data):
    query = data['query'].lower().strip()
    
    # If the query is empty, return empty suggestions
    if not query:
        emit('suggestions', {'suggestions': []})
        return
    
    # Create a list to hold filtered suggestions
    filtered_suggestions = []

    # Check each key in the sentence_suggestions
    for key, suggestions in sentence_suggestions.items():
        # Case-insensitive matching for query and key
        if query.startswith(key.lower()):
            filtered_suggestions.extend(suggestions)

    # Further filter suggestions to only include those that start with the current input
    filtered_suggestions = [s for s in filtered_suggestions if s.lower().startswith(query)]

    # If no suggestions match the full query, check for suggestions based on the last word
    if not filtered_suggestions:
        last_word = query.split()[-1]  # Get the last word
        for key, suggestions in sentence_suggestions.items():
            # Match the last word of the query with key and provide related suggestions
            if key.lower().startswith(last_word.lower()):
                filtered_suggestions.extend(suggestions)

    # Emit the filtered suggestions back to the client
    emit('suggestions', {'suggestions': filtered_suggestions})


if __name__ == '__main__':
    socketio.run(app, debug=True)