from firebase_admin import db

def log_crowd(count, density):
    db.reference("transitedge/crowd").set({
        "count": count,
        "density": density
    })