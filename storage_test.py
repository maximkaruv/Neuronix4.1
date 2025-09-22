from modules.storage import Storage
from pydantic import BaseModel
import numpy as np

class Document(BaseModel):
    title: str
    content: str
    source: str

def dummy_embed(doc: Document):
    return np.random.rand(4).astype("float32")

storage = Storage("db/faiss_store", dim=4, doc_store_path="db/docs.json", embed_fn=dummy_embed)

storage.reset()

# пушим документы
docs = [Document(title="A", content="Hello", source="src1"),
        Document(title="B", content="World", source="src2")]
ids = storage.push(docs)
print(ids)

# получаем все документы
print(storage.get_all_documents())

# обновляем документ с id=ids[0]
storage.update([ids[0]], [Document(title="A+", content="Hello Updated", source="src1")])
print(storage.get_all_documents())

# удаляем последний
storage.delete([ids[-1]])

# снова получаем все документы
print(storage.get_all_documents())

### python storage_test.py