import hashlib
from datetime import datetime, timezone
from shortener.domain.abstractions.hash_generator import HashGenerator


class Base62HashGenerator(HashGenerator):
    BASE62 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

    def generate(self, text: str, length: int = 7) -> str:
        timestamp = str(datetime.now(timezone.utc).timestamp())
        data = f"{text}:{timestamp}"

        hash_bytes = hashlib.md5(data.encode()).digest()

        num = int.from_bytes(hash_bytes[:6], "big")
        return self._encode_base62(num)[:length]

    def _encode_base62(self, num: int) -> str:
        if num == 0:
            return self.BASE62[0]

        result = []
        while num > 0:
            num, rem = divmod(num, 62)
            result.append(self.BASE62[rem])

        return "".join(reversed(result))
