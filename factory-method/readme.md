# Problema: Acceso a archivos en múltiples orígenes

En el proyecto necesitamos acceder a **archivos de comprobantes** que pueden estar en distintos orígenes:

- En la **carpeta local** del servidor.  
- En un servicio de nube como **Amazon S3**.  

---

## Situación actual

Para leer un archivo, es necesario crear manualmente la clase correspondiente y configurarla.

**Ejemplo en local:**

```python
local = LocalStorage(root_dir=".")
data = local.get("recibo1.txt")

s3 = S3Storage(bucket="mi-bucket", region="us-east-2")
data = s3.get("recibo1.txt")
```

#  El problema

Aunque esto funciona, el código cliente queda acoplado a las clases concretas
(LocalStorage, S3Storage).

Cada vez que incorporamos un nuevo tipo de almacenamiento o cambia la forma de inicializar uno existente, es necesario modificar el programa en múltiples lugares.