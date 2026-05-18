from sentence_transformers import SentenceTransformer
import chromadb

# 1. On initialise le modèle d'IA (léger et rapide)
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. On initialise la base de données (elle crée un dossier 'db' localement)
client = chromadb.PersistentClient(path="./health_db")
collection = client.get_or_create_collection(name="apple_health")

# 3. Tes phrases nettoyées: on les extracte du .txt et on enlève les retours à la ligne
sentences=[]
with open("forapi.txt", 'r', encoding='utf-8') as f: 
    for line in f:
        sentences.append(line[: -3])

# 4. On transforme les phrases en vecteurs et on les stock
embeddings = model.encode(sentences).tolist()

print('embedding', embeddings)
collection.add(
    documents=sentences,
    embeddings=embeddings,
    ids=[f"id{i}" for i in range(len(sentences))]
)

print("✅ Base de données de santé créée et indexée !")

# 5. On simule une question
query = "Combien de pas ai-je fait en 2025-08-16 ?"
query_vec = model.encode([query]).tolist()

# 6. On cherche les résultats les plus proches
results = collection.query(query_embeddings=query_vec, n_results=2)

print("\nQuestion :", query)
print("Réponses trouvées dans tes données :", results['documents'])