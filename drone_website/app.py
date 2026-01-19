from flask import Flask, render_template

app = Flask(__name__)
app.config['DEBUG'] = True

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/px4')
def px4():
    return render_template('px4.html')

@app.route('/qgc')
def qgc():
    return render_template('qgc.html')

@app.route('/ardupilot')
def ardupilot():
    return render_template('ardupilot.html')

@app.route('/missionplanner')
def mission_planner():
    return render_template('mission_planner.html')

@app.route('/setup')
def setup():
    return render_template('setup.html')

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
