from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["harcama_db"]
                           #mongodb'ye bağlanıyorum.Kullanıcılar ve harcamalar adında iki koleksiyonum var.Diğer dosyalar bu dosyayı import ederek veritabanına erişiyor.
users_col = db["users"]
expenses_col = db["harcamalar"]
categories_col = db["categories"]

