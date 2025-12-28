from db.db_connect import collection

# Test veri ekleme
collection.insert_one({"isim": "Deneme", "tutar": 100})
print("Veri eklendi!")
