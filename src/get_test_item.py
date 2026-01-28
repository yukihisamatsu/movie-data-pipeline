import boto3
from pprint import pprint

session = boto3.Session(profile_name="default", region_name="us-east-1")
table = session.resource("dynamodb").Table("dynamodb")

res = table.get_item(Key={"PK": "test", "SK": "test"})
pprint(res.get("Item"))
