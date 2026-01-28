import boto3

session = boto3.Session(
    profile_name="default",
    region_name="us-east-1"
)

dynamodb = session.resource("dynamodb")
table = dynamodb.Table("dynamodb")

test_data = {
    "PK": "test",
    "SK": "test",
    "name": "Taro Yamada",
    "age": 30,
    "address": {
        "city": "Tokyo",
        "country": "Japan"
    },
    "hobby": ["programming", "reading"]
}

response = table.put_item(Item=test_data)
print("put_item response:", response)
