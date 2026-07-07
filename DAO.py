from pymongo import MongoClient

class DAO:
    def __init__(self):
        self.client = MongoClient('mongodb://admin:mQhupl0geUCUUs%2FzNuD06SlS7ZXHNr96@76.13.225.159:27017/?authSource=admin')
        self.db = self.client['UsuariosNetflix']
        self.collection = self.db['Usuarios']
        
    def cerrarConexion(self):
        self.client.close()
        
    def registrar(self,datos):
        r = self.collection.insert_one(datos)
        return str(r.inserted_id)
    
    def modificar(self, id, datos):
        r = self.collection.update_one({"_id":id},{"$set":datos})
        return int(r.modified_count)
    
    def eliminar(self, id):
        r = self.collection.delete_one({"_id":id})
        return int(r.deleted_count)
    
    def listar(self, condicion):
        r = self.collection.find(condicion)
        return r
