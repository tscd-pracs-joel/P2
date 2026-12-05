# Práctica 2: Almacenamiento en la nube con AWS S3, AWS CLI y Boto3

## Entregables

| Entregable del enunciado | Archivo |
|---|---|
| Documento PDF explicando el trabajo realizado | [P2_Joel_Ojeda_Santana.pdf](P2_Joel_Ojeda_Santana.pdf) |
| Comandos para crear, listar, subir, descargar y eliminar objetos | [comandos.md](comandos.md) |
| Script Python con Boto3 parametrizado por bucket y prefijo | [src/s3_boto.py](src/s3_boto.py) |
| Capturas anonimizadas del ciclo completo | [figuras/](figuras/) |

## Ejecución del script

Requiere credenciales de AWS configuradas y la librería `boto3`. Desde la raíz del repositorio:

```bash
pip install boto3
python src/s3_boto.py <bucket> datos/2025/
```

El script sube `hola.txt`, lo lista, lo descarga y lo elimina.

## Capturas

| Paso | Captura |
|---|---|
| Crear el bucket | [1.1](figuras/1.1.png) |
| Listar | [1.2](figuras/1.2.png) |
| Subir | [1.3](figuras/1.3.png) |
| Descargar y eliminar objetos | [1.4](figuras/1.4.png) |
| Script parametrizado | [s3_boto](figuras/s3_boto.png) |
| Borrado del bucket: error por versiones | [3.6](figuras/3.6.png) |
| Borrado del bucket: solución | [3.6b](figuras/3.6b.png) |
