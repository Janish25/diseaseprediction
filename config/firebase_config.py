import pyrebase

firebaseConfig = {
    "apiKey": "AIzaSyC89Lfb18n1x2quIqMaifGyzy3dWF-4x10",
    "authDomain": "diseaseprediction-3c9de.firebaseapp.com",
    "projectId": "diseaseprediction-3c9de",
    "storageBucket": "diseaseprediction-3c9de.firebasestorage.app",
    "messagingSenderId": "760660419986",
    "appId": "1:760660419986:web:507d60bc75cb5a1381cd4b",
    "measurementId": "G-DJPLF1V6D2"
}

firebase = pyrebase.initialize_app(firebaseConfig)
auth = firebase.auth()
firebase = pyrebase.initialize_app(firebaseConfig)
auth = firebase.auth()
