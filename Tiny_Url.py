import random
class Codec:
    def __init__(self):
        self.encode_database={}
        self.decode_database={}
    def encode(self, longUrl):
        if longUrl in self.encode_database:
            return self.encode_database[longUrl]
        shortUrl="http://tinyurl.com/"
        for i in range(0,5):
            shortUrl+=str(random.randint(0,9))
        self.encode_database[longUrl]=shortUrl
        self.decode_database[shortUrl]=longUrl
        return shortUrl
    def decode(self, shortUrl):
        if shortUrl in self.decode_database:
            return self.decode_database[shortUrl]
        return None
        
obj=Codec()
print(obj.encode("https://www.google.com/search?q=amazon&oq=ama&gs_lcrp=EgZjaHJvbWUqEggAEAAYQxjjAhixAxiABBiKBTISCAAQABhDGOMCGLEDGIAEGIoFMhUIARAuGEMYxwEYsQMY0QMYgAQYigUyDQgCEC4YkQIYgAQYigUyDwgDEAAYQxixAxiABBiKBTISCAQQABhDGIMBGLEDGIAEGIoFMg8IBRAAGEMYsQMYgAQYigUyDAgGEAAYQxiABBiKBTIMCAcQABhDGIAEGIoFMgwICBAAGEMYgAQYigUyDwgJEAAYQxixAxiABBiKBdIBCDIzMTBqMGo3qAIIsAIB8QVCywst31pNbvEFQssLLd9aTW4&sourceid=chrome&ie=UTF-8"))
print(obj.encode("https://www.amazon.in/?&tag=googhydrabk1-21&ref=pd_sl_5szpgfto9i_e&adgrpid=155259813593&hvpone=&hvptwo=&hvadid=674893540034&hvpos=&hvnetw=g&hvrand=9210096223220758394&hvqmt=e&hvdev=c&hvdvcmdl=&hvlocint=&hvlocphy=9197649&hvtargid=kwd-64107830&hydadcr=14452_2316413&gad_source=1"))
