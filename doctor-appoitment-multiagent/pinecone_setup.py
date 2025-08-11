import os
from pinecone import Pinecone, ServerlessSpec
from sentence_transformers import SentenceTransformer
import uuid
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import DirectoryLoader
import glob

load_dotenv()

# Initialize Pinecone
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
if not PINECONE_API_KEY:
    raise ValueError("PINECONE_API_KEY not found in environment variables. Please set it in your .env file.")

pc = Pinecone(api_key=PINECONE_API_KEY)

# Initialize embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Index configuration - FIXED DIMENSION
INDEX_NAME = "dr-appointment-multiagent"
DIMENSION = 384  # Correct dimension for all-MiniLM-L6-v2 (was 1024)

def create_index():
    """Create Pinecone index if it doesn't exist"""
    try:
        # Check if index exists
        existing_indexes = pc.list_indexes()
        if INDEX_NAME not in [idx.name for idx in existing_indexes]:
            print(f"Creating index: {INDEX_NAME}")
            pc.create_index(
                name=INDEX_NAME,
                dimension=DIMENSION,
                metric="cosine",
                spec=ServerlessSpec(
                    cloud="aws",
                    region="us-east-1"
                )
            )
            print(f"Index {INDEX_NAME} created successfully!")
        else:
            print(f"Index {INDEX_NAME} already exists.")
        
        return pc.Index(INDEX_NAME)
    except Exception as e:
        print(f"Error creating index: {e}")
        raise

def load_documents_from_directory(directory_path="./doctor-appoitment-multiagent/data"):
    """Load and process documents from a directory containing PDFs and text files"""
    documents = []
    
    if not os.path.exists(directory_path):
        print(f"Directory {directory_path} does not exist. Creating it...")
        os.makedirs(directory_path)
        print(f"Please add your PDF and text files to {directory_path}")
        return documents
    
    # Load all PDF files in your directory
    pdf_files = glob.glob(os.path.join(directory_path, "*.pdf"))
    for pdf_file in pdf_files:
        print(f"Loading PDF: {pdf_file}")
        try:
            loader = PyPDFLoader(pdf_file)
            pdf_docs = loader.load()
            documents.extend(pdf_docs)
            print(f"Loaded {len(pdf_docs)} pages from {pdf_file}")
        except Exception as e:
            print(f"Error loading PDF {pdf_file}: {e}")
    
    # Load text files
    txt_files = glob.glob(os.path.join(directory_path, "*.txt"))
    for txt_file in txt_files:
        print(f"Loading text file: {txt_file}")
        try:
            loader = TextLoader(txt_file, encoding='utf-8')
            txt_docs = loader.load()
            documents.extend(txt_docs)
            print(f"Loaded {len(txt_docs)} documents from {txt_file}")
        except Exception as e:
            print(f"Error loading text file {txt_file}: {e}")
    
    return documents

def split_documents(documents, chunk_size=500, chunk_overlap=20):
    """Split documents into smaller chunks for better retrieval"""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
    )
    
    split_docs = text_splitter.split_documents(documents)
    print(f"Split {len(documents)} documents into {len(split_docs)} chunks")
    return split_docs

def verify_embedding_dimension():
    """Verify the actual embedding dimension of the model"""
    test_text = "This is a test sentence."
    embedding = model.encode(test_text)
    actual_dimension = len(embedding)
    print(f"Model embedding dimension: {actual_dimension}")
    if actual_dimension != DIMENSION:
        raise ValueError(f"Model dimension {actual_dimension} doesn't match configured dimension {DIMENSION}")
    return actual_dimension

def insert_hospital_knowledge_from_files():
    """Insert hospital knowledge from PDF and text files into Pinecone"""
    
    # Verify embedding dimension first
    verify_embedding_dimension()
    
    # Load documents from files
    print("Loading documents from files...")
    documents = load_documents_from_directory("./doctor-appoitment-multiagent/data")
    
    if not documents:
        print("No documents found. Using default knowledge base...")
        return insert_default_knowledge()
    
    # Split documents into chunks
    split_docs = split_documents(documents)
    
    # Create index
    index = create_index()
    
    # Generate embeddings and upsert to Pinecone
    vectors_to_upsert = []
    
    for i, doc in enumerate(split_docs):
        # Generate embedding for the text
        embedding = model.encode(doc.page_content).tolist()
        
        # Verify embedding dimension
        if len(embedding) != DIMENSION:
            raise ValueError(f"Embedding dimension {len(embedding)} doesn't match index dimension {DIMENSION}")
        
        # Extract metadata
        source = doc.metadata.get('source', 'unknown')
        page = doc.metadata.get('page', 0)
        
        # Prepare vector for upsert
        vector = {
            "id": f"doc_{i}_{uuid.uuid4().hex[:8]}",
            "values": embedding,
            "metadata": {
                "text": doc.page_content,
                "source": source,
                "page": page,
                "type": "document_chunk"
            }
        }
        vectors_to_upsert.append(vector)
    
    # Upsert vectors in batches
    batch_size = 100
    for i in range(0, len(vectors_to_upsert), batch_size):
        batch = vectors_to_upsert[i:i + batch_size]
        index.upsert(vectors=batch)
        print(f"Inserted batch {i//batch_size + 1}/{(len(vectors_to_upsert)-1)//batch_size + 1}")
    
    print(f"Successfully inserted {len(split_docs)} document chunks into Pinecone!")
    
    # Verify insertion
    stats = index.describe_index_stats()
    print(f"Index stats: {stats}")

def insert_default_knowledge():
    """Insert default hospital knowledge (fallback if no files found)"""
    
    # Verify embedding dimension first
    verify_embedding_dimension()
    
    hospital_knowledge = [
        {
            "id": "hours_weekday",
            "text": "Hospital operating hours: Monday through Friday 8:00 AM to 8:00 PM. We provide full medical services during these hours including consultations, procedures, and emergency care.",
            "category": "hours",
            "metadata": {"type": "operating_hours", "days": "weekday"}
        },
        {
            "id": "hours_weekend",
            "text": "Weekend hours: Saturday 9:00 AM to 5:00 PM, Sunday 10:00 AM to 4:00 PM. Limited services available on weekends - emergency care and urgent consultations only.",
            "category": "hours",
            "metadata": {"type": "operating_hours", "days": "weekend"}
        },
        {
            "id": "emergency_24_7",
            "text": "Emergency services are available 24/7, 365 days a year. Our emergency department is fully staffed with qualified doctors and nurses at all times.",
            "category": "emergency",
            "metadata": {"type": "emergency_services", "availability": "24_7"}
        }
    ]
    
    # Create index
    index = create_index()
    
    # Generate embeddings and upsert to Pinecone
    vectors_to_upsert = []
    
    for item in hospital_knowledge:
        # Generate embedding for the text
        embedding = model.encode(item["text"]).tolist()
        
        # Verify embedding dimension
        if len(embedding) != DIMENSION:
            raise ValueError(f"Embedding dimension {len(embedding)} doesn't match index dimension {DIMENSION}")
        
        # Prepare vector for upsert
        vector = {
            "id": item["id"],
            "values": embedding,
            "metadata": {
                "text": item["text"],
                "category": item["category"],
                **item["metadata"]
            }
        }
        vectors_to_upsert.append(vector)
    
    # Upsert vectors in batches
    batch_size = 10
    for i in range(0, len(vectors_to_upsert), batch_size):
        batch = vectors_to_upsert[i:i + batch_size]
        index.upsert(vectors=batch)
        print(f"Inserted batch {i//batch_size + 1}")
    
    print(f"Successfully inserted {len(hospital_knowledge)} default knowledge items into Pinecone!")



if __name__ == "__main__":
    print("Setting up Pinecone knowledge base...")
    print("This script will:")
    print("1. Look for PDF and text files in ./doctor-appoitment-multiagent/data directory")
    print("2. Process and chunk the documents")
    print("3. Insert them into Pinecone for retrieval")
    print(f"4. Using embedding model with dimension: {DIMENSION}")
    print()
    
    insert_hospital_knowledge_from_files()
    print("Setup complete!")



    """Below is output from my terminal of ai appointment multiagent there is one supervisor and two node are there information node and booking node there are no after supervisor node it's autonomous like it depends on llm if it has to end to the convo or not. like user ask a question it goes to supervisoro node it said send this to information node and response comes back from info node if supervisor is not satisfied it send back the same query and if it still not satisfied with ans it will keep on sending until he is satisfied i think my supervisor is sick it is sending back and forth response to information node in information node there tool like r8 now there is tool which calls pine cone api and extract relevant chunks and give back to information node as in first reply it has said it doesnot find answer from knowledge base but I think supervisor is sending back query again and again which causing my whole agent response time slower and result in more cost of api hitting. So I want you to help me out there I can share the output with you of my terminal you can view it and see what's happending and you can ask me for code snippets or ask me more questions for your clarifications"""