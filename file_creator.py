#This file contains the functions for generating and saving files based on user input, as well as resetting the file creator inputs in the Streamlit app.

#imports
import os
from groq import Groq
import streamlit as st

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

#This function has AI generate the contents of a file.
def generate_file_content(user_request):
    #This gives the AI parameters for the file creation
    system_prompt = (
            "You generate the contents of a basic text file or code file based on the user's request. "
            "Output ONLY the file contents. No greetings, no introductions, no explanations, "
            "no closing remarks, and no markdown formatting."
        )
    #This sends the request to the AI model to generate the file content
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "system", "content": system_prompt}, {"role": "user", "content": user_request}],
    )
    #Return the generated file content
    return response.choices[0].message.content

#This function saves the generated file content to a file with the specified name and extension.
def save_file(file_name, file_extension, file_content):
    full_name = f"{file_name}.{file_extension}"
    
    #This opens the file in write mode and encodes it, and in the same operation it writes the generated content to the file and saves it.
    with open(f"{full_name}", "w", encoding="utf-8") as f:
        f.write(file_content)
    #Returns the path of the file after it was saved
    return os.path.abspath(full_name)

#This function resets the file creator inputs in the session state.
def reset_file_creator():
    st.session_state.file_name_input = ""
    st.session_state.file_content_input = ""
    st.session_state.file_extension_input = ""
    st.session_state.pop("generated_content", None)

#This function creates the file creator interface in the Streamlit app.
def file_creator():
    file_name = st.text_input("Enter the name of the file (without extension):", key="file_name_input")
    file_extension = st.text_input("Enter the file extension (without the dot):", key="file_extension_input")
    request = st.text_area("What would you like this file to contain?", key="file_content_input")

    #Generate and save the file when the user clicks the button, and display a message with the file path.
    if st.button("Generate and Save File"):
        with st.spinner("Generating file content..."):
            file_content = generate_file_content(request)
            file_path = save_file(file_name, file_extension, file_content)
            st.session_state.generated_content = f"File '{file_name}.{file_extension}' has been created and saved at: {file_path}"

    if "generated_content" in st.session_state:
        st.success(st.session_state.generated_content)

        #Make another file button appears after the file is created.
        st.button("Make another file", on_click=reset_file_creator) #This button clears the input fields to prepare for another file creation

    #Create a button that opens the folder that the file was saved in.
    if st.button("Open folder"):
        os.startfile(os.path.dirname(os.path.abspath(__file__)))