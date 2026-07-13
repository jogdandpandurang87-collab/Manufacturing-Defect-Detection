import streamlit as st

from predict import predict_image

st.set_page_config(
    page_title="Manufacturing Defect Detection",
    page_icon="🏭"
)

st.title("🏭 Manufacturing Defect Detection")

st.write("Upload a product image to detect whether it is defective or non-defective.")

uploaded_file = st.file_uploader(
    "Choose an Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # Display uploaded image
    st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)

    if st.button("Predict"):

        prediction = predict_image(uploaded_file)

        st.subheader("Prediction")

        if prediction == "Defective":
            st.error("❌ Defective Product")

        else:
            st.success("✅ Non-Defective Product")