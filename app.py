
import streamlit as st
import pandas as pd
from pycaret.classification import *

st.title("AutoML: Tabular Playground Series Mar 2021")

st.markdown("""
Bu uygulama PyCaret AutoML framework'ü ile eğitilmiş bir sınıflandırma modelini kullanarak
Kaggle Tabular Playground Series (March 2021) yarışması için tahminler üretir.
""")

if "model_trained" not in st.session_state:
    st.session_state.model_trained = False

train = pd.read_csv("train.csv")
test = pd.read_csv("test.csv")

if st.button("AutoML Modeli Eğit ve Tahmin Yap"):
    s = setup(train, target="target", session_id=42, silent=True)
    best_model = compare_models()
    preds = predict_model(best_model, data=test)
    submission = pd.DataFrame({ "id": test["id"], "target": preds["Label"] })
    submission.to_csv("submission.csv", index=False)
    st.session_state.model_trained = True
    st.success("Model eğitildi ve tahminler tamamlandı. 'submission.csv' dosyası oluşturuldu.")

if st.session_state.model_trained:
    st.download_button(
        label="📥 submission.csv İndir",
        data=open("submission.csv", "rb"),
        file_name="submission.csv",
        mime="text/csv"
    )
