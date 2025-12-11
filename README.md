# TinyURL Encoder/Decoder -- Python (Simple In-Memory Version)

This project is a simple Python implementation of a **URL Shortener**
similar to TinyURL.\
It takes a long URL and converts it into a shorter, randomly generated
URL and can decode it back.

Your code uses:

-   **Random digits** to generate a short URL\
-   **Two dictionaries** to store encode/decode mappings\
-   **Pure Python**, no external files or database\
-   **Same URL returns the same short URL** (idempotent behavior)

------------------------------------------------------------------------

## 📌 Features

### 🔹 Encode Long URLs

Generates a short URL with a **5-digit random code**:

    http://tinyurl.com/12345

### 🔹 Decode Short URLs

Retrieves the original URL from a previously generated short URL.

### 🔹 Simple Dictionary Storage

The mappings are saved in two Python dictionaries:

  Variable            Purpose
  ------------------- --------------
  `encode_database`   long → short
  `decode_database`   short → long

### 🔹 Idempotent

Calling `encode()` repeatedly with the **same URL** returns the **same
short URL**.

------------------------------------------------------------------------

## 🧩 Code Used in This Project

``` python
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
print(obj.encode("https://www.google.com/..."))
print(obj.encode("https://www.amazon.in/..."))
```

------------------------------------------------------------------------

## 📦 Requirements

-   Python 3.x\
-   No external libraries needed

------------------------------------------------------------------------

## 🚀 How to Run

``` bash
python tinyurl.py
```

------------------------------------------------------------------------

## 📌 Limitations

-   No collision checking\
-   No persistent storage\
-   Only numeric short codes\
-   5-digit randomness → 100,000 unique combinations

------------------------------------------------------------------------

## 🏗 Future Improvements

-   Base62 encoding\
-   Database support\
-   REST API\
-   Collision prevention

------------------------------------------------------------------------
