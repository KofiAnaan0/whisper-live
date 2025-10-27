import os
from huggingface_hub import snapshot_download
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get token from environment
token = os.getenv("HF_TOKEN")

if not token:
    raise ValueError("HF_TOKEN not found. Please set your Hugging Face token in the .env file")

try:
    print("Downloading model from Hugging Face...")
    
    # Download the model
    model_path = snapshot_download(
        repo_id="Kofi24/asr-whisper-tiny-ct2-int8",
        local_dir="./whisper-model",
        local_dir_use_symlinks=False,
        token=token
    )
    
    print(f"✓ Model successfully downloaded to: {model_path}")
    
except Exception as e:
    print(f"✗ Error downloading model: {e}")
    raise