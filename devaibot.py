# In this project, I will create an AI chatbot named Dev, an assistant that answers software programming questions and explains software concepts.

#To run open a new terminal and enter  python -m streamlit run devaibot.py


#imports
import random
import time
import re
import streamlit as st
from groq import Groq
from news_ticker import show_ticker, show_view_button
from file_creator import file_creator
from language_database import language_db, make_db, find_mentioned_language


# Give Groq the api key from streamlit secret file
client = Groq(api_key = st.secrets["GROQ_API_KEY"])


#function to print fake messages
def print_messages():
    st.write("Encrypting data...")
    time.sleep(0.5)
    st.write("Managing storage...")
    time.sleep(0.4)
    st.write("Contacting servers...")
    time.sleep(0.3)
    st.write("Storing data...")
    time.sleep(0.3)
    st.write("Storing data success!")
    time.sleep(0.1)
    st.write("Encryption success!")
    time.sleep(0.1)
    st.write("Agent contact success!")
    time.sleep(0.1)

#function to create a blinking effect for the title
def blink_title(text, color):
    title_placeholder = st.empty()
    title_placeholder.markdown(
        #custom CSS markdown 
        f"""
        <style>
        @keyframes sharp-blink {{
            0% {{ opacity: 1; }}
            50%, 100% {{ opacity: 0; }}
        }}
        </style>
        <h1 style="color: {color}; animation: sharp-blink 0.2s steps(1, end) 4 forwards;">
            {text}
        </h1>
        """,
        unsafe_allow_html=True,
    )
    time.sleep(0.5)
    title_placeholder.empty()

#function to display access granted message with blinking effect
def grant_access():
    blink_title("ACCESS GRANTED", "#00ff41")

#function to display access denied message with blinking effect
def deny_access():
    blink_title("ACCESS DENIED", "#ff4b4b")

#function to set tab icon and title
def set_page_config():
    st.set_page_config(page_title="Devbot: Your Personal AI Programming Assistant", page_icon="🤖")

#function to customize the webpage title
def show_title():
    st.title("Welcome to Devbot, your personal software programming AI Chatbot")

#function to customize sidebar
def show_sidebar_info():
    st.sidebar.title("About Devbot")
    st.sidebar.write("Devbot is an AI chatbot assistant that answers software programming questions and explains software concepts powered by Groq. He was created by Gavin, an IT student at SNHU as a project for his scripting class.")


# Define the predetermined response function
def chatbot_response(user_input, file_text=None):
    # Dictionary of predefined responses
    responses = {
        "hey" : "Hey! How can I assist you today?",
        "hi" : "Hi there! What can I do for you?",
        "hello" : "Hello!",
        "what is your purpose" : "I am an AI assistant to help you answer software programming questions and explain software concepts.",
        "who made you" : "I was made by Gavin",
        "what is your purpose?" : "I am an AI assistant to help you answer software programming questions and explain software concepts.",
        "who made you?" : "I was made by Gavin",
    }
    
    # Change the input to lowercase and strip
    user_input = user_input.lower().strip()

    # Return the generated response or predefined message
    if user_input in responses:
        time.sleep(random.uniform(0.5, 1.0))  # Simulate random typing delay on rapid predetemined responses
        return responses[user_input]

    #In this part, I give my chatbot identity, personality, and roles.
    else:
        system_prompt = "You are Dev, an ai chatbot assistant that answers software programming questions and explains software concepts. Do not overexplain. Only provide answers related to software programming and development."

        if file_text: #Give the AI the contents of the file if it was uploaded, so it can analyze and debug it
            user_input = f"{user_input}\n\nHere is the file:\n{file_text}"
        
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b", #gpt model
            messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": user_input}],
        )
    return response.choices[0].message.content #return the response from the chatbot

def show_elements():
    #Show sidebar
    show_sidebar_info()
    #Set the page configuration and title
    set_page_config()
    #Show the title of the page
    show_title()
    #Show the news ticker at the top of the page
    show_ticker()
    #Show the view button for the news ticker
    show_view_button()
    #change the page title and icon
    st.set_page_config(page_title="Devbot: Your Personal AI Programming Assistant", page_icon="🤖")


#Define the main function.
def main():

    #I will use session state to store the user's name and messages so that they persist across reruns of the app.

    #I call the make_db function to create the database if it doesn't exist.
    make_db()

    #Check if the user's name is stored in the session state, if not initialize it to an empty string.
    if "name" not in st.session_state:
        st.session_state.name = ""

    #Get the user's name from the session state to call name variable later in the program.
    name = st.session_state.name


    #This is the prompt that hosts a text input box for the user. This box dissapears after use.
    if st.session_state.name == "":
        prompt_area = st.empty()

        with prompt_area.container():
            st.write("Please enter your name in the text box below.")
            with st.form("name_form", clear_on_submit=True):
                typed = st.text_input("Name", label_visibility="collapsed")
                submitted = st.form_submit_button("Enter")

        if submitted:
            prompt_area.empty()  # removes the prompt, text box, and button

            message = typed.strip()
            
            #Here I use a regular expression to check if the name starts with a capital letter and is followed by lowercase letters. If it doesn't match, access is denied and the page reruns. If it matches, access is granted and the name is stored in the session state.
            is_name = re.fullmatch(r"[A-Z][a-z]+", message)
            
            if not is_name:
                deny_access()
                st.rerun()
            else:
                fake_area = st.empty()
                with fake_area.container():
                    st.write("Checking name...")
                    time.sleep(len(typed) * 0.1)  # Simulate a delay based on the length of the name
                    st.session_state.name = typed.strip()
                    print_messages()

                fake_area.empty()  # removes the fake messages

                grant_access()

                #clear access granted message and fake messages
                time.sleep(0.2)
                st.rerun()
        return

    name = st.session_state.name  # Update the name variable after the user has entered their name

    show_elements()
    
    #This line creates a radio button in the sidebar that allows the user to switch between chat mode, file creator mode (part of the optional feature), and language database mode.
    mode = st.sidebar.radio("Mode", ["Chat", "File Creator", "Language DB"])
    if mode == "File Creator":
        file_creator()
        return
    if mode == "Language DB":
        language_db()
        return


    #This line creates a file uploader in the sidebar that allows the user to upload a Python file for debugging.
    uploaded = st.sidebar.file_uploader("Upload a file to debug", type=[])
    if uploaded:
        file_text = uploaded.read().decode("utf-8")
    else:
        file_text = ""

    #This line prints a greeting message from the assistant after the user has entered their name.
    st.chat_message("assistant", avatar="🤖").write(f"How can I help you {name}?") #prints after name is entered

    #This line checks if the current programming language mentioned in the chat is stored in the session state, if not it initializes it to None.
    if "current_language" not in st.session_state:
        st.session_state.current_language = None

    #Check if the user has any messages in the session state, if not initialize an empty list.
    if "messages" not in st.session_state:
        st.session_state.messages = []

    #Display the chat messages from the session state.
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"], avatar="🤖" if msg["role"] == "assistant" else "👤"):
            st.write(msg["content"])

    #This line makes the input box for the user to chat with Dev appear on the screen.
    user_input = st.chat_input("Chat with Dev: ")
    
    #If the user has entered a message, save it to the session state and generate a response from the chatbot.
    if user_input:
        
        #save user message to session state
        st.session_state.messages.append({"role": "user", "content": f"{name}: {user_input}"})

        found = find_mentioned_language(user_input)
        if found:
            st.session_state.current_language = found

        #print user message
        st.chat_message("user", avatar="👤").write(f"{name}: {user_input}")

        #generate and print assistant response
        with st.spinner("Dev is thinking..."):
            response = chatbot_response(user_input, file_text)

        #save assistant response to session state
        st.session_state.messages.append({"role": "assistant", "content": f"{response}"})

        #print assistant response
        st.chat_message("assistant", avatar="🤖").write(f"{response}")

    #If a programming language was mentioned in the user's input, display its details in the sidebar.
    if st.session_state.current_language is not None:
        lang_name, info = st.session_state.current_language
        st.sidebar.subheader("Language Info")
        st.sidebar.info(
            f"**{lang_name}**\n\n"
            f"Creator: {info['creator']}\n\n"
            f"Year: {info['year']}\n\n"
            f"Type: {info['type']}"
        )
    else:
        st.sidebar.subheader("Language Info")
        st.sidebar.info("No programming language mentioned yet.")

#Call main
main()