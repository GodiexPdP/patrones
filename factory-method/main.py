from abc import ABC, abstractmethod
from pathlib import Path
import boto3

class Storage(ABC):
    @abstractmethod
    def put(self, data: bytes, key: str) -> str:
        pass

    @abstractmethod
    def get(self, key: str) -> bytes:
        pass

class LocalStorage(Storage):
    def __init__(self, root_dir: str):
        self.root_dir = Path(root_dir)
        self.root_dir.mkdir(parents=True, exist_ok=True)

    def put(self, data: bytes, key: str) -> str:
        path = self.root_dir / key
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return str(path)

    def get(self, key: str) -> bytes:
        path = self.root_dir / key
        return path.read_bytes()

class S3Storage(Storage):
    def __init__(self, bucket: str, region: str):
        self.bucket = bucket
        self.client = boto3.client("s3", region_name=region)

    def put(self, data: bytes, key: str) -> str:
        self.client.put_object(Bucket=self.bucket, Key=key, Body=data)
        return f"s3://{self.bucket}/{key}"

    def get(self, key: str) -> bytes:
        obj = self.client.get_object(Bucket=self.bucket, Key=key)
        return obj["Body"].read()

if __name__ == "__main__":
    local = LocalStorage(root_dir=".")
    try:
        data = local.get("recibo1.txt")
        print("Local ->", data.decode())
    except FileNotFoundError:
        print("Archivo local no encontrado en la carpeta actual")

    s3 = S3Storage(bucket="capacitacion-patrones", region="us-east-2")
    try:
        data = s3.get("2025/recibo2.txt")
        print("S3 ->", data.decode())
    except Exception as e:
        print("Error S3:", e)
