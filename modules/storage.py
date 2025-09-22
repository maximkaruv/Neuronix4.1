from pydantic import BaseModel
from .vector_store import VectorStore
from .documents_store import DocumentsStore

class Document(BaseModel):
    title: str
    content: str
    source: str

class Storage:
    def __init__(self, vector_store_path: str, dim: int, doc_store_path: str, embed_fn):
        self.vector_store = VectorStore(vector_store_path, dim)
        self.doc_store = DocumentsStore(doc_store_path)
        self.embed_fn = embed_fn

    def push(self, documents: list[Document]):
        existing_ids = list(map(int, self.doc_store.get_all_ids()))
        start_id = max(existing_ids, default=0) + 1
        ids = [start_id + i for i in range(len(documents))]

        self.doc_store.set(ids, [doc.dict() for doc in documents])
        vectors = [self.embed_fn(doc) for doc in documents]
        self.vector_store.set(ids, vectors)

        self.doc_store.save()
        self.vector_store.save()

        return ids

    def update(self, ids: list[int], documents: list[Document]):
        self.doc_store.set(ids, [doc.dict() for doc in documents])
        vectors = [self.embed_fn(doc) for doc in documents]
        self.vector_store.set(ids, vectors)
        self.doc_store.save()
        self.vector_store.save()

    def delete(self, ids: list[int]):
        self.doc_store.delete(ids)
        self.vector_store.delete(ids)
        self.doc_store.save()
        self.vector_store.save()

    def get_all_documents(self) -> list[tuple[int, Document]]:
        ids = list(map(int, self.doc_store.get_all_ids()))
        return [(i, Document(**self.doc_store.docs[str(i)])) for i in ids]

    def reset(self):
        self.doc_store.reset()
        self.vector_store.reset()
        self.doc_store.save()
        self.vector_store.save()