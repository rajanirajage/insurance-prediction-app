# Insurance Prediction App 🩺💰

This project is a machine learning web app that predicts insurance charges based on user inputs like age, BMI, smoking status, etc.

## 🛠 Tech Stack
- Python
- Flask
- scikit-learn
- Docker
- HTML (Jinja templates)

## 🚀 How to Run Locally
```bash
pip install -r requirements.txt
python train_model.py
python app.py

## Folder Structure
.
├── app.py
├── train_model.py
├── insurance_model_pipeline.pkl
├── requirements.txt
├── Dockerfile
└── templates/
    └── form.html
|--data
        |---Insurance_Prediction.CSV
# NOTE:after running this above file you can go for model_deployements process

# Model_deployment on ASW with EC2
- Create a Account on AWS and use following file to complete the process of model deployment

# Insurance_Prediction_Project

├── app.py
├── templates/
│   └── form.html
├── insurance_model_pipeline.pkl
├── requirements.txt
└── Dockerfile
