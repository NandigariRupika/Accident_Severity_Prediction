from django.db.models import Count
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
import datetime
import openpyxl
import pandas as pd
import numpy as np
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
from sklearn.ensemble import VotingClassifier
import warnings
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.metrics import accuracy_score
from sklearn.metrics import f1_score
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from catboost import CatBoostClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import VotingClassifier
from sklearn.preprocessing import LabelEncoder
from django.http import JsonResponse
import joblib
import pandas as pd


# Create your views here.
from Remote_User.models import ClientRegister_Model,road_accident_prediction,detection_ratio,detection_accuracy

def login(request):


    if request.method == "POST" and 'submit1' in request.POST:

        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            enter = ClientRegister_Model.objects.get(username=username,password=password)
            request.session["userid"] = enter.id

            return redirect('ViewYourProfile')
        except:
            pass

    return render(request,'RUser/login.html')

def Register1(request):

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phoneno = request.POST.get('phoneno')
        country = request.POST.get('country')
        state = request.POST.get('state')
        city = request.POST.get('city')
        ClientRegister_Model.objects.create(username=username, email=email, password=password, phoneno=phoneno,
                                            country=country, state=state, city=city)

        return render(request, 'RUser/Register1.html')
    else:
        return render(request,'RUser/Register1.html')

def ViewYourProfile(request):
    userid = request.session['userid']
    obj = ClientRegister_Model.objects.get(id= userid)
    return render(request,'RUser/ViewYourProfile.html',{'object':obj})






def Predict_Road_Accident_Status(request):

    if request.method == "POST":

        Reference_Number = request.POST.get('Reference_Number')
        State = request.POST.get('State')
        Area_Name = request.POST.get('Area_Name')
        Traffic_Rules_Viaolation = request.POST.get('Traffic_Rules_Viaolation')
        Vechile_Load = request.POST.get('Vechile_Load')
        Time = request.POST.get('Time')
        Road_Class = request.POST.get('Road_Class')
        Road_Surface = request.POST.get('Road_Surface')
        Lighting_Conditions = request.POST.get('Lighting_Conditions')
        Weather_Conditions = request.POST.get('Weather_Conditions')
        Person_Type = request.POST.get('Person_Type')
        Sex = request.POST.get('Sex')
        Age = int(request.POST.get('Age'))
        Type_of_Vehicle = request.POST.get('Type_of_Vehicle')

        # ---------------- ACCIDENT MODEL ----------------
        accident_model = joblib.load("accident_model.pkl")
        accident_columns = joblib.load("accident_columns.pkl")
        accident_scaler = joblib.load("accident_scaler.pkl")

        input_data = pd.DataFrame([{
            'Traffic_Rules_Viaolation': Traffic_Rules_Viaolation,
            'Vechile_Load': Vechile_Load,
            'Road_Surface': Road_Surface,
            'Weather_Conditions': Weather_Conditions,
            'Person_Type': Person_Type,
            'Age': Age,
            'Type_of_Vehicle': Type_of_Vehicle
        }])

        input_data = pd.get_dummies(input_data)
        input_data = input_data.reindex(columns=accident_columns, fill_value=0)
        input_data = accident_scaler.transform(input_data)

        accident_pred = accident_model.predict(input_data)
        accident_prob = accident_model.predict_proba(input_data)
        accident_conf = max(accident_prob[0]) * 100

        # ---------------- NO ACCIDENT ----------------
        if accident_pred[0] == 0:

            result = "No Accident"
            severity_result = "Not Applicable"
            severity_conf = 0

        else:

            # ---------------- SEVERITY MODEL ----------------
            severity_model = joblib.load("severity_model.pkl")
            severity_columns = joblib.load("severity_columns.pkl")
            severity_scaler = joblib.load("severity_scaler.pkl")

            input_data = pd.DataFrame([{
                'Traffic_Rules_Viaolation': Traffic_Rules_Viaolation,
                'Vechile_Load': Vechile_Load,
                'Road_Surface': Road_Surface,
                'Weather_Conditions': Weather_Conditions,
                'Person_Type': Person_Type,
                'Age': Age,
                'Type_of_Vehicle': Type_of_Vehicle
            }])

            input_data = pd.get_dummies(input_data)
            input_data = input_data.reindex(columns=severity_columns, fill_value=0)
            input_data = severity_scaler.transform(input_data)

            severity_pred = severity_model.predict(input_data)
            severity_prob = severity_model.predict_proba(input_data)
            severity_conf = max(severity_prob[0]) * 100

            if severity_pred[0] == 1:
                severity_result = "Minor"
            elif severity_pred[0] == 2:
                severity_result = "Serious"
            else:
                severity_result = "Fatal"

            result = "Accident"

        # ---------------- SAVE TO DATABASE ----------------
        road_accident_prediction.objects.create(
            Reference_Number=Reference_Number,
            State=State,
            Area_Name=Area_Name,
            Traffic_Rules_Viaolation=Traffic_Rules_Viaolation,
            Vechile_Load=Vechile_Load,
            Time=Time,
            Road_Class=Road_Class,
            Road_Surface=Road_Surface,
            Lighting_Conditions=Lighting_Conditions,
            Weather_Conditions=Weather_Conditions,
            Person_Type=Person_Type,
            Sex=Sex,
            Age=Age,
            Type_of_Vehicle=Type_of_Vehicle,
            SVM=severity_result
        )

        return render(request, 'RUser/Predict_Road_Accident_Status.html', {
            'objs': severity_result,
            'confidence': round(accident_conf, 2),
            'severity': severity_result,
            'severity_conf': round(severity_conf, 2)
        })

    return render(request, 'RUser/Predict_Road_Accident_Status.html')

def Hotspot_Prediction(request):
    return render(request, 'RUser/hotspot_prediction.html')

def get_hotspots(request):

    # Load trained accident model
    accident_model = joblib.load("accident_model.pkl")
    accident_columns = joblib.load("accident_columns.pkl")
    accident_scaler = joblib.load("accident_scaler.pkl")

    # Example hotspot locations (you can expand later)
    cities = [
        {"city":"Chennai - OMR", "lat":12.9346, "lon":80.2310},
        {"city":"Mumbai - Andheri", "lat":19.1136, "lon":72.8697},
        {"city":"Delhi - AIIMS", "lat":28.5672, "lon":77.2100},
        {"city":"Bangalore - Silk Board", "lat":12.9177, "lon":77.6227},
    ]

    hotspot_results = []

    for city in cities:

        # Dummy input (you can improve using real DB data)
        input_data = pd.DataFrame([{
            'Traffic_Rules_Viaolation': 'Over Speeding',
            'Vechile_Load': 'Normally Loaded',
            'Road_Surface': 'Dry',
            'Weather_Conditions': 'Fine without high winds',
            'Person_Type': 'Driver',
            'Age': 35,
            'Type_of_Vehicle': 'Car'
        }])

        input_data = pd.get_dummies(input_data)
        input_data = input_data.reindex(columns=accident_columns, fill_value=0)
        input_data = accident_scaler.transform(input_data)

        pred = accident_model.predict(input_data)
        prob = accident_model.predict_proba(input_data)
        confidence = round(max(prob[0]) * 100, 2)

        if pred[0] == 0:
            risk = "Low"
        else:
            risk = "High"

        hotspot_results.append({
            "city": city["city"],
            "lat": city["lat"],
            "lon": city["lon"],
            "risk": risk,
            "score": confidence
        })

    return JsonResponse(hotspot_results, safe=False)