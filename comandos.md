# Comandos de AWS CLI utilizados

## Crear y listar

```bash
BUCKET=tscd-s3-bati
aws s3api create-bucket --bucket $BUCKET --region us-east-1
aws s3 ls
aws s3 ls s3://$BUCKET
```

## Subir

```bash
mkdir -p output datos/2025/enero
echo "hola s3" > output/hola.txt
aws s3 cp output/hola.txt s3://$BUCKET/hogar/hola.txt
echo "1,2,3" > datos/2025/enero/nums.csv
aws s3 sync datos/ s3://$BUCKET/datos/
```

## Descargar y eliminar

```bash
aws s3 cp s3://$BUCKET/hogar/hola.txt output/hola_descargado.txt
aws s3 rm s3://$BUCKET/hogar/hola.txt
```

## Versionado

```bash
aws s3api put-bucket-versioning --bucket $BUCKET --versioning-configuration Status=Enabled
aws s3api get-bucket-versioning --bucket $BUCKET
echo "version one" > output/hola.txt
aws s3 cp output/hola.txt s3://$BUCKET/hogar/hola.txt
echo "version two" > output/hola.txt
aws s3 cp output/hola.txt s3://$BUCKET/hogar/hola.txt
aws s3api list-object-versions --bucket $BUCKET --prefix hogar/hola.txt

VID=<VERSION_ID>
aws s3api get-object --bucket $BUCKET --key hogar/hola.txt --version-id $VID output/hola_version_antigua.txt
aws s3api delete-object --bucket $BUCKET --key hogar/hola.txt --version-id $VID
```

## Limpieza

```bash
aws s3 rm s3://$BUCKET --recursive
# Fails with BucketNotEmpty because old versions remain
aws s3api delete-bucket --bucket $BUCKET --region us-east-1
# Delete every version and then the bucket
python -c "import boto3; b = boto3.resource('s3').Bucket('tscd-s3-bati'); b.object_versions.delete(); b.delete()"
aws s3 ls
```
