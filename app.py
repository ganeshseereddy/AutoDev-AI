import streamlit as st
import os
import zipfile
import io
from contextlib import redirect_stdout
from main import AutoDevAI

def zip_directory(directory_path, zip_path):
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(directory_path):
            for file in files:
                full_path = os.path.join(root, file)
                # Ensure the path in the zip starts from the project name
                rel_path = os.path.relpath(full_path, os.path.dirname(directory_path))
                zipf.write(full_path, rel_path)

st.set_page_config(page_title="AutoDev AI", page_icon="🚀")

st.title("🚀 AutoDev AI – Multi-Agent Software Engineering")
st.markdown("Build entire software projects from natural language requirements using local LLMs.")

user_input = st.text_area("Describe the project you want to build:", placeholder="e.g., Build a Python Calculator Application")

if st.button("Build Project"):
    if user_input:
        with st.spinner("AutoDev AI is working..."):
            autodev = AutoDevAI()
            
            f = io.StringIO()
            with redirect_stdout(f):
                # run() now returns the actual path of the built project
                project_path = autodev.run(user_input)
            
            progress_text = f.getvalue()
            st.text_area("Build Progress:", value=progress_text, height=300)

            if project_path and os.path.exists(project_path):
                project_name = os.path.basename(project_path)
                zip_filename = f"{project_name}.zip"
                zip_directory(project_path, zip_filename)

                with open(zip_filename, "rb") as f:
                    st.download_button(
                        label="Download Generated Project",
                        data=f,
                        file_name=zip_filename,
                        mime="application/zip"
                    )
                st.success(f"Project '{project_name}' built successfully!")
            else:
                st.error("Project generation failed or directory not found.")
    else:
        st.warning("Please describe the project first.")