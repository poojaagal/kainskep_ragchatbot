import pandas as pd
try:
    from langchain_core.documents import Document
except ImportError:
    from langchain.schema import Document


from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

df = pd.read_csv("sales_data.csv")

documents = []
for _, row in df.iterrows():
    text = f"""
    Customer {row.full_name} from {row.city}, {row.country}
    ordered {row.quantity} unit(s) of {row.product_name}
    in category {row.category}
    on {row.order_date}.
    Order status: {row.order_status}.
    Item price: {row.item_price}.
    """
    documents.append(Document(page_content=text))

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma.from_documents(
    documents,
    embeddings,
    persist_directory="chroma_db"
)

vectorstore.persist()
print("✅ Vector database created")
