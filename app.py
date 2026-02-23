import streamlit as st
import boto3
from botocore.exceptions import ClientError

# ---------------------------
# CONFIG
# ---------------------------
BUCKET_NAME = "clouddrive-lite-tamannayadav" 

s3 = boto3.client("s3", region_name="ap-south-1")

# ---------------------------
# UI
# ---------------------------
st.title("☁️ CloudDrive Pro")

user_name = st.text_input("Enter your name")

if user_name:

    st.success(f"Welcome {user_name} 👋")

    user_folder = f"{user_name}/"

    # ---------------------------
    # Upload Section
    # ---------------------------
    st.subheader("📤 Upload File")
    uploaded_file = st.file_uploader("Choose a file")

    if uploaded_file is not None:
        try:
            s3.upload_fileobj(
                uploaded_file,
                BUCKET_NAME,
                user_folder + uploaded_file.name
            )
            st.success("File uploaded successfully!")
        except Exception as e:
            st.error(f"Upload failed: {e}")

    # ---------------------------
    # List Files
    # ---------------------------
    st.subheader("📁 Your Files")

    try:
        response = s3.list_objects_v2(
            Bucket=BUCKET_NAME,
            Prefix=user_folder
        )

        if "Contents" in response:
            for obj in response["Contents"]:
                file_key = obj["Key"]

                if file_key.endswith("/"):
                    continue

                file_name = file_key.split("/")[-1]

                col1, col2 = st.columns([4,1])

                col1.write(file_name)

                # Download button
                file_obj = s3.get_object(Bucket=BUCKET_NAME, Key=file_key)
                file_data = file_obj["Body"].read()

                col2.download_button(
                    label="Download",
                    data=file_data,
                    file_name=file_name
                )

        else:
            st.info("No files uploaded yet.")

    except ClientError as e:
        st.error(f"Error accessing bucket: {e}")
