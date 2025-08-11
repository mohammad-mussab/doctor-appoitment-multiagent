import os
import ssl
import requests
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

# Handle SSL issues
try:
    ssl._create_default_https_context = ssl._create_unverified_context
    logger.info("SSL context set to unverified")
except Exception as e:
    logger.warning(f"Could not set SSL context: {e}")

# Load API key from environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found in environment variables. Please set it in your .env file.")

logger.info(f"API Key loaded: {OPENAI_API_KEY[:10]}...{OPENAI_API_KEY[-4:]}")

def test_openai_connection():
    """Test OpenAI API connectivity"""
    try:
        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json"
        }
        response = requests.get("https://api.openai.com/v1/models", headers=headers, timeout=10)
        if response.status_code == 200:
            logger.info("OpenAI API connection successful")
            return True
        else:
            logger.error(f"OpenAI API returned status code: {response.status_code}")
            logger.error(f"Response: {response.text}")
            return False
    except Exception as e:
        logger.error(f"Failed to connect to OpenAI API: {e}")
        return False

class LLMModel:
    def __init__(self, model_name="gpt-4o"):
        if not model_name:
            raise ValueError("Model is not defined.")
        
        # Test connection first
        if not test_openai_connection():
            logger.warning("OpenAI API connection test failed, but proceeding with model initialization")
        
        self.model_name = model_name
        try:
            self.openai_model = ChatOpenAI(
                model=self.model_name,
                timeout=30,
                max_retries=3
            )
            logger.info(f"ChatOpenAI model '{model_name}' initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize ChatOpenAI model: {e}")
            raise
        
    def get_model(self):
        return self.openai_model

if __name__ == "__main__":
    llm_instance = LLMModel()  
    llm_model = llm_instance.get_model()
    response=llm_model.invoke("hi")

    print(response)