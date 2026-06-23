import asyncio


store = {}
def parse_resp(data: bytes):
    prefixe = chr(data[0])
    
    line, rest = data[1:].split(b"\r\n")
    
    pass
async def handle_client(reader, writer):
    while True:
        data = await reader.read(1024)
        if not data:
            break
        

async def main():
    server = await asyncio.start_server(handle_client, "127.0.0.1", 6379)
    async with server:
        await server.serve_forever()
        
asyncio.run(main())