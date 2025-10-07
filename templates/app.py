{% comment %} from flask import Flask,render_template, request
import pickle

app = Flask(__name__)
#load the model
model=pickle.load(open('savemodel.sav', 'rb'))

@app.route('/')
def home():
    return render_template('login.html')


@app.route('/predict', methods=['GET'])
def predict():
    sepal_length = request.args.get('sepal_length')
    sepal_width = request.args.get('sepal_width')
    petal_length = request.args.get('petal_length')
    petal_width = request.args.get('petal_width')
    result = model.predict([[sepal_length,sepal_width,petal_length,petal_width]])[0]
    return render_template('predict.html',pred=result)

if __name__ == '__main__':
    app.run(debug=True) {% endcomment %}

