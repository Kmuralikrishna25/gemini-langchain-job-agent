# Semantic similarity calculation between resume and job description

# tools/similarity.py

from sentence_transformers import SentenceTransformer, util

# Load the model once (global, efficient)
model = SentenceTransformer("all-MiniLM-L6-v2")


def docs_to_texts(docs):
    """
    Convert LangChain Document objects into plain text strings.
    """
    return [doc.page_content for doc in docs]


def get_embeddings(docs):
    """
    Returns embeddings for a list of LangChain Documents.
    """
    texts = docs_to_texts(docs)
    embeddings = model.encode(texts, convert_to_tensor=True)
    return embeddings


def get_single_embedding(docs):
    """
    Returns one embedding for the entire resume/job description.
    Useful when you want a single vector representation.
    """
    full_text = " ".join(docs_to_texts(docs))
    embedding = model.encode(full_text, convert_to_tensor=True)
    return embedding


def cosine_similarity(resume_docs, job_docs):
    """
    Compute cosine similarity between resume and job description.
    Both inputs must be List[Document].
    """
    resume_embedding = get_single_embedding(resume_docs)
    job_embedding = get_single_embedding(job_docs)

    score = util.cos_sim(resume_embedding, job_embedding)
    return float(score[0][0])


def batch_cosine_similarity(resume_docs, job_docs):
    """
    Compare each resume chunk against each job chunk (matrix form).
    Useful for deeper analysis.
    """
    resume_embeddings = get_embeddings(resume_docs)
    job_embeddings = get_embeddings(job_docs)

    similarity_matrix = util.cos_sim(resume_embeddings, job_embeddings)
    return similarity_matrix
