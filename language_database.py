#This file contains the functions for managing a programming language database, including adding, updating, deleting, and viewing programming languages and their details.

#imports
import shelve
import streamlit as st


#This is the database section of the code that allows the user to add, update, delete, and view programming languages and their details.

#This is the UI for the programming language database that allows the user to interact with the database through a Streamlit interface.
def language_db():
    st.subheader("Programming Language Database")

    #One dropdown decides which section of the page is shown
    action = st.selectbox("What would you like to do?", ["Show all", "Search", "Add", "Update", "Delete"])

    #Depending on the user's selection, the appropriate section of the page is displayed.
    if action == "Show all":
        all_languages = get_all()
        for name, info in all_languages.items():
            st.write(f"{name}: created by {info['creator']} in {info['year']}, type: {info['type']}")

    #Search action
    elif action == "Search":
        search_name = st.text_input("Language to search for:")
        if st.button("Search"):
            result = get_language(search_name)
            if result is None:
                st.error("No record found.")
            else:
                name, info = result
                st.write(f"{name}: created by {info['creator']} in {info['year']}, type: {info['type']}")

    #Add action
    elif action == "Add":
        new_name = st.text_input("Language name:")
        new_creator = st.text_input("Creator:")
        new_year = st.number_input("Year created:", min_value=1940, max_value=2100, value=2000)
        new_type = st.text_input("Type (interpreted, compiled, markup):")
        if st.button("Add"):
            success, message = add_language(new_name, new_creator, new_year, new_type)
            if success:
                st.success(message)
            else:
                st.error(message)

    #Update action
    elif action == "Update":
        update_name = st.text_input("Language to update:")
        update_field = st.selectbox("Field to change:", ["creator", "year", "type"])
        update_value = st.text_input("New value:")
        if st.button("Update"):
            try:
                success, message = update_language(update_name, update_field, update_value)
                if success:
                    st.success(message)
                else:
                    st.error(message)
            except ValueError:
                st.error("Year must be a number.")

    #Delete action
    elif action == "Delete":
        delete_name = st.text_input("Language to delete:")
        if st.button("Delete"):
            success, message = delete_language(delete_name)
            if success:
                st.success(message)
            else:
                st.error(message)


#Here I name the database
DB_NAME = 'languages.db'

#This function creates the database and populates it with some initial programming languages if it is empty.
def make_db():
    with shelve.open(DB_NAME) as languages:
        if len(languages) == 0:
            languages['Python'] = {'creator': 'Guido van Rossum', 'year': 1991, 'type': 'interpreted'}
            languages['Java'] = {'creator': 'James Gosling', 'year': 1995, 'type': 'compiled'}
            languages['C++'] = {'creator': 'Bjarne Stroustrup', 'year': 1985, 'type': 'compiled'}
            languages['JavaScript'] = {'creator': 'Brendan Eich', 'year': 1995, 'type': 'interpreted'}
            languages['HTML'] = {'creator': 'Tim Berners-Lee', 'year': 1993, 'type': 'markup'}
            languages['C#'] = {'creator': 'Anders Hejlsberg', 'year': 2000, 'type': 'compiled'}

#This function finds a key in the database that matches the given name, ignoring case and whitespace.
def find_key(languages, name):
    for key in languages:
        if key.lower() == name.strip().lower():
            return key
    return None

#This function retrieves all programming languages and their details from the database and returns them as a dictionary.
def get_all():
    with shelve.open(DB_NAME) as languages:
        return {key: dict(value) for key, value in languages.items()}

#This function retrieves a programming language's details from the database if it exists, and returns the name and details as a dictionary, or None if it doesn't exist.
def get_language(name):
    with shelve.open(DB_NAME) as languages:
        key = find_key(languages, name)
        if key is None:
            return None
        return key, dict(languages[key])

#This function adds a new programming language to the database if it doesn't already exist, and returns a success message or an error message if it does exist.
def add_language(name, creator, year, lang_type):
    with shelve.open(DB_NAME) as languages:
        if find_key(languages, name):
            return False, f"{name} already exists. Use update instead."
        languages[name.strip()] = {'creator': creator.strip(), 'year': int(year), 'type': lang_type.strip()}
        return True, f"Added {name}."

#This function updates a programming language's details in the database if it exists, and returns a success message or an error message if it doesn't exist.
def update_language(name, field, new_value):
    with shelve.open(DB_NAME) as languages:
        key = find_key(languages, name)
        if key is None:
            return False, f"No record found for '{name}'."
        record = languages[key]
        record[field] = int(new_value) if field == 'year' else new_value
        languages[key] = record
        return True, f"Updated {key}."

#This function deletes a programming language from the database if it exists, and returns a success message or an error message if it doesn't exist.
def delete_language(name):
    with shelve.open(DB_NAME) as languages:
        key = find_key(languages, name)
        if key is None:
            return False, f"No record found for '{name}'."
        del languages[key]
        return True, f"Deleted {key}."

#This function finds the programming language mentioned in the user's input text and returns the name and details as a tuple, or None if no language is mentioned.
def find_mentioned_language(text):
    text = text.lower()
    best_match = None

    for lang_name, info in get_all().items():
        if lang_name.lower() in text:
            # Keep the longest name that matches
            if best_match is None or len(lang_name) > len(best_match[0]):
                best_match = (lang_name, info)

    return best_match  # (name, info) or None