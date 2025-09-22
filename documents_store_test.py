from modules.documents_store import DocumentsStore

store = DocumentsStore("documents.json")

store.set(1, {"title": "Doc1", "text": "Hello"})
store.set([2,3], [{"title":"Doc2"},{"title":"Doc3"}])

print(store.get_all_ids())  # ['1', '2', '3']

store.delete(2)
store.save()

### python documents_store_test.py