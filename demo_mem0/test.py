import redis
r = redis.Redis(host="localhost", port=6379, db=0)
result = r.set(name="testValue", value="testvalue", ex=360)
print("Set result:", result)
print("All keys after set:", list(r.scan_iter("*")))
