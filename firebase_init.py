import firebase_admin
from firebase_admin import credentials

cred = credentials.Certificate("firebase_key.json")  #firebase key is private thus we have added this

firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://YOUR_PROJECT.firebaseio.com/'  #database URL is private thus we have added this 
})
