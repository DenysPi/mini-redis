import asyncio



store = {}
async def parse_resp(reader):
    line = await reader.readline()
    
    if not line:
        raise Exception("Connection closed")
    prefixe = chr(line[0])
    
    content = line[1:].strip()
    
    if prefixe == "+":
        return content.decode()
    elif prefixe == "-":
        return Exception(line.decode())
    elif prefixe == ":":
        return int(content)
    elif prefixe == "$":
        n = int(content)
        if n ==-1:
            return None
        data = await reader.readexactly(n + 2)
        return data[:-2].decode()
    elif prefixe =="*":
        n = int(content)
        
        return [await parse_resp(reader)for i in range(n)]
    
async def handle_client(reader, writer):
    while True:
        try:
            parts = await parse_resp(reader)
            print(f"recu: {parts}")
            writer.write(dispatch(parts))
            await writer.drain()
            
        except Exception as e:
            print(f"Error occurred: {e}")
            writer.close()
            await writer.wait_closed()
            break
        
        
def dispatch(parts):
    
    cmd = parts[0].upper()
    
    if cmd == "PING":
        return b"+PONG\r\n" 
    elif cmd =="CLIENT":
        return b"+OK\r\n"
    
    elif cmd == "SET":
        store[parts[1]] = parts[2]
        return b"+OK\r\n"
        
    elif cmd == "GET":
        valeur = store.get(parts[1])
        if valeur is None:
            return b"$-1\r\n"
        return f"${len(valeur)}\r\n{valeur}\r\n".encode()
        
    elif cmd =="DEL":
        count = 0
        for val in parts[1:]:
            if store.pop(val, None) is not None:
                count+=1
        return f":{count}\r\n".encode()
    
    elif cmd =="EXISTS":
        val = store.get(parts[1])
        if val is not None:
            return f":1\r\n".encode()
        return f":0\r\n".encode()
    
    elif cmd == "INCRBY":
        try:
            val = str(int(store.get(parts[1], "0")) + int(parts[2]))
            store[parts[1]] = val
            return f":{val}\r\n".encode()
        except ValueError:
            return b"-ERR value is not an integer or out of range\r\n"
    
    elif cmd =="KEYS":
        n = len(store.keys())
        result = f"*{n}\r\n"
        for key in store.keys():
            result += f"${len(key)}\r\n{key}\r\n"
        return result.encode()
            
    elif cmd == "FLUSHALL":
        store.clear()
        return b"+OK\r\n"
    
    else:
        return f"-ERR unknown command '{cmd}'\r\n".encode()

async def main():
    server = await asyncio.start_server(handle_client, "127.0.0.1", 6379)
    async with server:
        await server.serve_forever()
        
if __name__ == "__main__":
    asyncio.run(main())