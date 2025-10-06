import json

# import requests


def lambda_handler(event, context):
    input = event
    print("i have to get back in track")
    print("test change")
    print(event)


    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "I Know I Can be what i wanna be",
            # "location": ip.text.replace("\n", "")
        }),
    }
