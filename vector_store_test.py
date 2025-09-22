from modules.vector_store import VectorStore

store = VectorStore("faiss_store", 4)

store.set(1, [0.1, 0.2, 0.3, 0.4])  # одиночный вектор
store.set([2,3], [[0.2,0.1,0.4,0.3],[0.9,0.9,0.9,0.9]])  # батч

print(store.search([0.1,0.2,0.3,0.5], k=2))  # [[1, 2]]
print(store.get_all_ids())  # [1, 2, 3]
store.save()

### python vector_store_test.py