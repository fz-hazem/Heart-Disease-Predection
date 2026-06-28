import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from PIL import Image
import streamlit as st



heart_df = pd.read_csv('heart_disease_data.csv')


x = heart_df.drop('target', axis=1)
y = heart_df['target']


x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.33, random_state=42)
model = LogisticRegression(max_iter=1000) 
model.fit(x_train, y_train)



st.title("Heart Disease Prediction Model")


try:
    img = Image.open("heart.jpg")
    st.image(img, width=200)
except FileNotFoundError:
    st.warning("heart.jpg not found, skipping image display.")


input_text = st.text_input("Provide the input data in the form of comma-separated values:")

if st.button("Predict"):
    if input_text.strip() == "":
        st.error("Please enter some values first.")
    else:
        try:
            
            sprted_input = input_text.split(",")
            
            #
            if len(sprted_input) != 13:
                st.error(f"Expected 13 values, but received {len(sprted_input)}. Please check your data.")
            else:
                np_df = np.asarray(sprted_input, dtype=float)
                
                
                reshaped_df = np_df.reshape(1, -1)
                prediction = model.predict(reshaped_df)
                
                
                st.markdown("---")
                if prediction[0] == 0:
                    st.success("This person does not have heart disease.")
                else:
                    st.error("This person has heart disease.")
                
        except ValueError:
            st.error("Invalid input data format. Ensure all values are numbers separated by commas (no letters or special characters).")
        
        st.markdown("---")
st.subheader("About Data")
st.write(heart_df)
st.write(heart_df.head())
with st.expander("View Raw Dataset"):
    st.write(heart_df)