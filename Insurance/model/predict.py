import pickle
import pandas as pd

#import the ml model
with open('model/model.pkl','rb') as f:
    model = pickle.load(f)

#Can get from ml flow
MODEL_VERSION = '1.0.0'

#get class labels from the model
class_labels = model.classes_.tolist()

def predict_output(user_input:dict):
    df = pd.DataFrame([user_input])

    predicted_class = str(model.predict(df)[0])
    
    probabilities = model.predict_proba(df)[0]
    confidence = max(probabilities)

    class_probs = {label: float(round(probability, 4)) for label, probability in zip(class_labels, probabilities)}
    return {
        'predicted_category': predicted_class,
        'confidence': float(round(confidence, 4)),
        'class_probabilities': class_probs
    }
