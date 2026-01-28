import os
import boto3
from boto3.dynamodb.conditions import Attr

REGION = "us-east-1"
TABLE_NAME = "dynamodb"

def scan_all(table, filter_expression=None):
    items = []
    kwargs = {}
    if filter_expression is not None:
        kwargs["FilterExpression"] = filter_expression

    response = table.scan(**kwargs)
    items.extend(response.get("Items", []))

    while "LastEvaluatedKey" in response:
        response = table.scan(ExclusiveStartKey=response["LastEvaluatedKey"], **kwargs)
        items.extend(response.get("Items", []))

    return items

def main():
    # 例：aws configure済みならこの形が一番ラク（Access Keyをコードに埋めない）
    session = boto3.Session(profile_name="default", region_name=REGION)
    dynamodb = session.resource("dynamodb")
    table = dynamodb.Table(TABLE_NAME)

    # moviesだけ取りたい例（PKが "MOVIE#..." のものだけ）
    data = scan_all(table, filter_expression=Attr("PK").begins_with("MOVIE#"))

    print("movie items:", len(data))
    print("sample:", data[:1])

if __name__ == "__main__":
    main()
