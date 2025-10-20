import redis

class Producto:
    def __init__(self, id=None, nombre=None, precio=None, descripcion=None):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.descripcion = descripcion

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'precio': str(self.precio),
            'descripcion': self.descripcion
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data.get('id'),
            nombre=data.get('nombre'),
            precio=float(data.get('precio', 0)),
            descripcion=data.get('descripcion')
        )

class ProductoModel:
    def __init__(self):
        self.redis = redis.Redis(host='localhost', port=6379, db=0)

    def crear(self, producto):
        key = f"producto:{producto.id}"
        self.redis.hset(key, mapping=producto.to_dict())
        return producto

    def leer(self, id):
        key = f"producto:{id}"
        data = self.redis.hgetall(key)
        if data:
            return Producto.from_dict({k.decode(): v.decode() for k, v in data.items()})
        return None

    def actualizar(self, producto):
        key = f"producto:{producto.id}"
        self.redis.hset(key, mapping=producto.to_dict())
        return producto

    def borrar(self, id):
        key = f"producto:{id}"
        return self.redis.delete(key) > 0

    def listar_todos(self):
        keys = self.redis.keys("producto:*")
        productos = []
        for key in keys:
            data = self.redis.hgetall(key)
            if data:
                productos.append(Producto.from_dict({k.decode(): v.decode() for k, v in data.items()}))
        return productos