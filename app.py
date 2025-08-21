import numpy as np
from flask import Flask, request, jsonify, render_template
from sklearn.preprocessing import StandardScaler
import pickle
import pdfkit

app = Flask(__name__)
model = pickle.load(open('gradient_model.pkl','rb'))

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/low')
def low():
    return render_template('Low.html')

@app.route('/moderate')
def moderate():
    return render_template('Moderate.html')

@app.route('/high')
def high():
    return render_template('High.html')

@app.route('/check')
def check():
    return render_template('Check.html')

@app.route('/predict',methods=['POST'])
def predict():
    int_features1 =[[float(x) for x in request.form.values()]]
    prediction1 = round(((model.predict_proba(int_features1)[0,1])*100),2)
    prediction2=model.predict(int_features1)

    if prediction2==0:
        return render_template('Low.html',prediction_text=prediction1)
    
    else:
        if (prediction1<=70):
            rule1=int_features1[0][12]
            rule2=int_features1[0][15]
            if int_features1[0][22]==0:
                rule3="Never"
            elif int_features1[0][22]==1:
                rule3="Rarely"
            elif int_features1[0][22]==2:
                rule3="Sometimes"
            else:
                rule3="Usually"
        
            if int_features1[0][20]==0:
                rule4="After More than 2 Hours"
            elif int_features1[0][20]==1:
                rule4="Per Every 2 Hours"
            elif int_features1[0][20]==2:
                rule4="Per Every 20 Minutes"
            else:
                rule4="Per Every 60 Minutes"

            if int_features1[0][17]==0:
                rule5="Greater than forearm length"
            else:
                rule5="Less than forearm length"

            if int_features1[0][18]==0:
                rule6="Above Eye Level"
            elif int_features1[0][18]==1:
                rule6="At Eye Level"
            else:
                rule6="Below eye Level"
        
            return render_template('Moderate.html',prediction_text=prediction1,pred1=rule1,pred2=rule2,pred3=rule3,pred4=rule4,pred5=rule5,pred6=rule6)

        else:
            rule1=int_features1[0][12]
            rule2=int_features1[0][15]
            if int_features1[0][22]==0:
                rule3="Never"
            elif int_features1[0][22]==1:
                rule3="Rarely"
            elif int_features1[0][22]==2:
                rule3="Sometimes"
            else:
                rule3="Usually"
        
            if int_features1[0][20]==0:
                rule4="After More than 2 Hours"
            elif int_features1[0][20]==1:
                rule4="Per Every 2 Hours"
            elif int_features1[0][20]==2:
                rule4="Per Every 20 Minutes"
            else:
                rule4="Per Every 60 Minutes"

            if int_features1[0][17]==0:
                rule5="Greater than forearm length"
            else:
                rule5="Less than forearm length"

            if int_features1[0][18]==0:
                rule6="Above Eye Level"
            elif int_features1[0][18]==1:
                rule6="At Eye Level"
            else:
                rule6="Below eye Level"
        
            return render_template('High.html',prediction_text=prediction1,pred1=rule1,pred2=rule2,pred3=rule3,pred4=rule4,pred5=rule5,pred6=rule6)

if __name__ == "__main__":
    app.run(debug=True)