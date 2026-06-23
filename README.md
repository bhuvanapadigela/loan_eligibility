git clone https://github.com/bhuvanapadigela/loan_eligibility.git


cd loan_eligibility_streamlit


python -m venv venv


venv\Scripts\activate


pip install -r requirements.txt


python generate_dataset.py


python train_model.py


streamlit run app.py
