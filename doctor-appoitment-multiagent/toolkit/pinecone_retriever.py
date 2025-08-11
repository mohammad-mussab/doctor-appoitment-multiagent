import os
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
from typing import Optional
from langchain_core.tools import tool
load_dotenv()

# Pinecone configuration
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = "dr-appointment-multiagent"

# Initialize Pinecone and embedding model (lazy loading)
_pc: Optional[Pinecone] = None
_model: Optional[SentenceTransformer] = None
_index = None

def get_pinecone_components():
    """Initialize Pinecone components if not already initialized"""
    global _pc, _model, _index
    
    if _pc is None or _model is None or _index is None:
        if not PINECONE_API_KEY:
            raise ValueError("PINECONE_API_KEY not found in environment variables")
        
        # Connect to Pinecone
        _pc = Pinecone(api_key=PINECONE_API_KEY)
        
        # Load embedding model
        _model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Get the index
        _index = _pc.Index(INDEX_NAME)
    
    return _pc, _model, _index


def get_hospital_information(query: str):
    try:
        pc, model, index = get_pinecone_components()
        
        # Generate embedding for the query
        query_embedding = model.encode(query).tolist()
        
        search_results = index.query(
            vector=query_embedding,
            top_k=3,
            include_metadata=True
        )

        matches = getattr(search_results, "matches", [])
        for match in matches:
            print(match)



        if matches:
            response_parts = []
            for match in matches:
                score = match.score
                metadata = match.metadata
                
                if score > 0.5 and metadata and 'text' in metadata:
                    response_parts.append(metadata['text'])
            
            if response_parts:
                return "\n\n".join(response_parts)

        
        return "I couldn't find specific information about that. Please contact our main number (555) 123-4567 for more details."
    
    except Exception as e:
        return f"I'm having trouble accessing the hospital information database right now. Error: {str(e)}"


# Test the function
query = "What are the opening and closing hours?"
print(get_hospital_information(query))