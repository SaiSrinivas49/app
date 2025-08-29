from flask import Flask, request, jsonify
import re

app = Flask(__name__)

# ----- USER DETAILS -----
FULL_NAME = "john_doe"
DOB = "17091999"   # format: ddmmyyyy
EMAIL = "john@xyz.com"
ROLL_NUMBER = "ABCD123"

# Generate user_id
USER_ID = f"{FULL_NAME.lower()}_{DOB}"

def process_data(data):
    even_numbers = []
    odd_numbers = []
    alphabets = []
    special_characters = []
    total_sum = 0

    for item in data:
        if item.isdigit():  # Numbers
            num = int(item)
            if num % 2 == 0:
                even_numbers.append(item)
            else:
                odd_numbers.append(item)
            total_sum += num
        elif item.isalpha():  # Alphabets
            alphabets.append(item.upper())
        else:  # Special characters
            special_characters.append(item)

    # Concatenation of all alphabetical characters in reverse with alternating caps
    concat_string = ""
    all_alpha = "".join([a for a in data if a.isalpha()])[::-1]
    for i, ch in enumerate(all_alpha):
        concat_string += ch.upper() if i % 2 == 0 else ch.lower()

    return {
        "is_success": True,
        "user_id": USER_ID,
        "email": EMAIL,
        "roll_number": ROLL_NUMBER,
        "odd_numbers": odd_numbers,
        "even_numbers": even_numbers,
        "alphabets": alphabets,
        "special_characters": special_characters,
        "sum": str(total_sum),
        "concat_string": concat_string
    }

@app.route('/bfhl', methods=['POST'])
def bfhl():
    try:
        content = request.get_json()
        data = content.get("data", [])
        response = process_data(data)
        return jsonify(response), 200
    except Exception as e:
        return jsonify({
            "is_success": False,
            "error": str(e)
        }), 400


if __name__ == '__main__':
    app.run(host="127.0.0.1",port=5000,debug=True)
