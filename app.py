import streamlit as st
from ultralytics import YOLO
from PIL import Image
from collections import Counter

model = YOLO("best.pt")

st.title("Vehicle Detection System")

uploaded = st.file_uploader(
    "Upload Image",
    type=["jpg","jpeg","png"]
)

if uploaded:

    image = Image.open(uploaded)

    results = model(image)

    annotated = results[0].plot()

    st.image(
        annotated,
        caption="Detection Results"
    )

    counter = Counter()

    for box in results[0].boxes:

        cls = int(box.cls[0])

        counter[model.names[cls]] += 1

    st.write("Vehicle Statistics")

    for k,v in counter.items():
        st.write(f"{k}: {v}")