# import asyncio
# from main import parse_resp

import redis

r = redis.Redis(host='localhost', port=6379, decode_responses=True, protocol=2)
print(r.ping())  

r.set("foo", "bar")
print(r.get("foo"))        
print(r.get("inexistant")) 

# DEL
r.set("a", "1")
r.set("b", "2")
print(r.delete("a", "b", "c"))  

# EXISTS
r.set("x", "hello")
print(r.exists("x"))       
print(r.exists("zzz"))     

# INCR
r.set("compteur", "0")
print(r.incr("compteur"))  
print(r.incr("compteur")) 

# KEYS
r.set("nom", "denis")
r.set("age", "20")
print(r.keys())            

# FLUSHALL
r.flushall()
print(r.keys())     




# async def test():
#     reader = asyncio.StreamReader()
    
#     reader.feed_data(b"+OK\r\n")
#     print(await parse_resp(reader))  
    
#     reader.feed_data(b":42\r\n")
#     print(await parse_resp(reader))
    
#     reader.feed_data(b"$5\r\nhello\r\n")
#     print(await parse_resp(reader))
    
#     reader.feed_data(b"$-1\r\n")
#     print(await parse_resp(reader))

#     reader.feed_data(b"*3\r\n$3\r\nSET\r\n$3\r\nfoo\r\n$3\r\nbar\r\n")
#     print(await parse_resp(reader))
# asyncio.run(test())