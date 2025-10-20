import redis

r = redis.Redis(host='localhost', port=6379, db=0)

r.delete('ranking')
r.zadd('ranking', {'Ana': 100, 'Luis': 200, 'Carlos': 150})

ranking = r.zrevrange('ranking', 0, -1, withscores=True)
print("Ranking de puntuaciones:")
for nombre, puntuacion in ranking:
    print(f"{nombre.decode()}: {int(puntuacion)}")
