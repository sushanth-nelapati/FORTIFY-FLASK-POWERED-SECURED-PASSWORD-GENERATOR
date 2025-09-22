from flask import Flask, request, render_template, jsonify
import random
import string

app = Flask(__name__)

# Function to generate a password based on given criteria
def generate_password(length=12, uppercase=True, lowercase=True, special=True, numbers=True):
    # Initialize an empty string to collect character choices
    characters = ""
    
    # Add character sets based on the selected criteria
    if uppercase:
        characters += string.ascii_uppercase
    if lowercase:
        characters += string.ascii_lowercase
    if special:
        characters += string.punctuation
    if numbers:
        characters += string.digits

    # If no character sets are selected, return an error message
    if not characters:
        return "Select at least one option"
    
    # Generate the password by randomly choosing characters from the selected sets
    password = ''.join(random.choice(characters) for i in range(length))
    return password

# Route to render the main page
@app.route('/')
def index():
    return render_template('index.html')

# Route to handle password generation requests
@app.route('/generate', methods=['POST'])
def generate():
    # Get password length from the form (default to 12 if not provided)
    length = int(request.form.get('length', 12))
    
    # Get criteria from the form
    uppercase = 'uppercase' in request.form
    lowercase = 'lowercase' in request.form
    special = 'special' in request.form
    numbers = 'numbers' in request.form
    
    # Generate the password
    password = generate_password(length, uppercase, lowercase, special, numbers)
    
    # Return the generated password as a JSON response
    return jsonify(password=password)

# Run the app in debug mode
if __name__ == '__main__':
    app.run(debug=True)