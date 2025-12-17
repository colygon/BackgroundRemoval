"""
Enhanced Streamlit App with CrewAI Integration
Agent 49 - Background Removal with AI Agents
"""

import streamlit as st
from rembg import remove
from PIL import Image
import numpy as np
from io import BytesIO
import base64
import os
import traceback
import time
from crew import BackgroundRemovalCrew

st.set_page_config(layout="wide", page_title="AI Agent Background Remover")

st.write("## AI-Powered Background Removal with CrewAI")
st.write(
    ":robot_face: This enhanced version uses CrewAI with three specialized AI agents "
    "working together to analyze, process, and optimize your images. "
    "Try the **AI Agent Mode** for intelligent processing or use **Quick Mode** for instant results. "
    "This code is open source and available on GitHub. "
    "Special thanks to [rembg](https://github.com/danielgatis/rembg) and [CrewAI](https://www.crewai.com/)!"
)

# Sidebar configuration
st.sidebar.write("## Upload and Settings :gear:")

# Processing mode selection
processing_mode = st.sidebar.radio(
    "Processing Mode",
    ["Quick Mode", "AI Agent Mode"],
    help="Quick Mode: Fast background removal. AI Agent Mode: Multi-agent intelligent processing with analysis and optimization."
)

# Increased file size limit
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# Max dimensions for processing
MAX_IMAGE_SIZE = 2000  # pixels

# Download the fixed image
def convert_image(img):
    buf = BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()
    return byte_im

# Resize image while maintaining aspect ratio
def resize_image(image, max_size):
    width, height = image.size
    if width <= max_size and height <= max_size:
        return image

    if width > height:
        new_width = max_size
        new_height = int(height * (max_size / width))
    else:
        new_height = max_size
        new_width = int(width * (max_size / height))

    return image.resize((new_width, new_height), Image.LANCZOS)

@st.cache_data
def process_image_quick(image_bytes):
    """Process image with caching to avoid redundant processing"""
    try:
        image = Image.open(BytesIO(image_bytes))
        # Resize large images to prevent memory issues
        resized = resize_image(image, MAX_IMAGE_SIZE)
        # Process the image
        fixed = remove(resized)
        return image, fixed
    except Exception as e:
        st.error(f"Error processing image: {str(e)}")
        return None, None

def process_image_with_crew(upload):
    """Process image using CrewAI agents"""
    try:
        start_time = time.time()
        progress_bar = st.sidebar.progress(0)
        status_text = st.sidebar.empty()

        status_text.text("Initializing AI Agents...")
        progress_bar.progress(10)

        # Save uploaded file temporarily
        temp_input = "/tmp/temp_input.png"
        temp_output = "/tmp/temp_output.png"

        if isinstance(upload, str):
            # Default image path
            temp_input = upload
        else:
            # Save uploaded file
            image = Image.open(upload)
            image.save(temp_input)

        status_text.text("AI Agents analyzing image...")
        progress_bar.progress(30)

        # Initialize and run crew
        crew = BackgroundRemovalCrew()

        status_text.text("AI Agents processing...")
        progress_bar.progress(50)

        result = crew.process_image(temp_input, temp_output)

        progress_bar.progress(90)
        status_text.text("Loading results...")

        # Load original and processed images
        original = Image.open(temp_input)
        processed = Image.open(temp_output)

        # Display results
        col1.write("Original Image :camera:")
        col1.image(original)

        col2.write("AI-Processed Image :robot_face:")
        col2.image(processed)

        # Show agent insights
        with st.sidebar.expander("AI Agent Insights", expanded=True):
            st.write(result)

        # Prepare download button
        st.sidebar.markdown("\n")
        st.sidebar.download_button(
            "Download AI-processed image",
            convert_image(processed),
            "ai_processed.png",
            "image/png"
        )

        progress_bar.progress(100)
        processing_time = time.time() - start_time
        status_text.text(f"AI processing completed in {processing_time:.2f}s")

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.sidebar.error("Failed to process with AI agents")
        print(f"Error in process_image_with_crew: {traceback.format_exc()}")

def fix_image_quick(upload):
    """Quick mode processing"""
    try:
        start_time = time.time()
        progress_bar = st.sidebar.progress(0)
        status_text = st.sidebar.empty()

        status_text.text("Loading image...")
        progress_bar.progress(10)

        # Read image bytes
        if isinstance(upload, str):
            # Default image path
            if not os.path.exists(upload):
                st.error(f"Default image not found at path: {upload}")
                return
            with open(upload, "rb") as f:
                image_bytes = f.read()
        else:
            # Uploaded file
            image_bytes = upload.getvalue()

        status_text.text("Processing image...")
        progress_bar.progress(30)

        # Process image (using cache if available)
        image, fixed = process_image_quick(image_bytes)
        if image is None or fixed is None:
            return

        progress_bar.progress(80)
        status_text.text("Displaying results...")

        # Display images
        col1.write("Original Image :camera:")
        col1.image(image)

        col2.write("Processed Image :wrench:")
        col2.image(fixed)

        # Prepare download button
        st.sidebar.markdown("\n")
        st.sidebar.download_button(
            "Download processed image",
            convert_image(fixed),
            "fixed.png",
            "image/png"
        )

        progress_bar.progress(100)
        processing_time = time.time() - start_time
        status_text.text(f"Completed in {processing_time:.2f} seconds")

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.sidebar.error("Failed to process image")
        print(f"Error in fix_image_quick: {traceback.format_exc()}")

# UI Layout
col1, col2 = st.columns(2)
my_upload = st.sidebar.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

# Information about limitations
with st.sidebar.expander("Image Guidelines"):
    st.write("""
    - Maximum file size: 10MB
    - Large images will be automatically resized
    - Supported formats: PNG, JPG, JPEG
    - AI Agent Mode requires OPENAI_API_KEY
    - Quick Mode: ~1-3 seconds
    - AI Agent Mode: ~10-30 seconds
    """)

# Process the image based on selected mode
if my_upload is not None:
    if my_upload.size > MAX_FILE_SIZE:
        st.error(f"The uploaded file is too large. Please upload an image smaller than {MAX_FILE_SIZE/1024/1024:.1f}MB.")
    else:
        if processing_mode == "AI Agent Mode":
            # Check for API key
            if not os.getenv("OPENAI_API_KEY"):
                st.warning("AI Agent Mode requires OPENAI_API_KEY environment variable. Falling back to Quick Mode.")
                fix_image_quick(upload=my_upload)
            else:
                process_image_with_crew(upload=my_upload)
        else:
            fix_image_quick(upload=my_upload)
else:
    # Try default images
    default_images = ["./zebra.jpg", "./wallaby.png"]
    for img_path in default_images:
        if os.path.exists(img_path):
            if processing_mode == "AI Agent Mode" and os.getenv("OPENAI_API_KEY"):
                process_image_with_crew(img_path)
            else:
                fix_image_quick(img_path)
            break
    else:
        st.info("Please upload an image to get started!")
