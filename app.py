from flask import Flask, render_template, request
import re

app = Flask(__name__)

def extract_numbers_text1(text1):
    return set(int(n) for n in re.findall(r'\d+', text1))

def extract_numbers_text2(text2):
    return set(int(n) for n in re.findall(r'\d+', text2))

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None

    if request.method == 'POST':
        text1 = request.form.get('text1', '')
        text2 = request.form.get('text2', '')

        numbers_text1 = extract_numbers_text1(text1)
        numbers_text2 = extract_numbers_text2(text2)

        if numbers_text1 == numbers_text2:
            result = "Numbers match exactly."
        else:
            # Sort numbers for nicer display
            result = f"Numbers do not match.<br>Numbers in Text 1: {sorted(numbers_text1)}<br>Numbers in Text 2: {sorted(numbers_text2)}"

        return render_template('index.html', result=result, text1=text1, text2=text2)

    # GET request
    return render_template('index.html', result=result, text1='', text2='')

if __name__ == '__main__':
    app.run(debug=True)