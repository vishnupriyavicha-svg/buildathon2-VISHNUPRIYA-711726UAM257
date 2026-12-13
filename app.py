from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    mood = request.form['mood']

    if mood == 'Happy':
        message = "Keep smiling! Have a wonderful day!"
    elif mood == 'Sad':
        message = "Stay strong! Better days are coming!"
    elif mood == 'Angry':
        message = "Take a deep breath and relax!"
    elif mood == 'Excited':
        message = "Enjoy your excitement!"
    else:
        message = "Take some rest and enjoy your day!"

    return render_template('index.html',
                           message=message,
                           selected=mood)

if __name__ == '__main__':
    app.run(debug=True)