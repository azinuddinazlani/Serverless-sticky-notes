import json
import uuid
from datetime import datetime
import boto3
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource("dynamodb")
TABLE_NAME = "StickyNotes"
table = dynamodb.Table(TABLE_NAME)


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            # important for browser later
            "Access-Control-Allow-Origin": "*",
        },
        "body": json.dumps(body),
    }


def lambda_handler(event, context):
    http_method = event.get("httpMethod")
    path = event.get("path", "")

    # For debugging
    print("Event:", json.dumps(event))

    # GET /notes  -> list all notes
    if http_method == "GET" and path == "/notes":
        return list_notes()

    # POST /notes -> create a new note
    if http_method == "POST" and path == "/notes":
        body = event.get("body")
        if not body:
            return response(400, {"error": "Missing request body"})

        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            return response(400, {"error": "Invalid JSON"})

        content = data.get("content")
        color = data.get("color")  # frontend will send random color

        if not content:
            return response(400, {"error": "content is required"})

        return create_note(content, color)

    # DELETE /notes/{id}
    if http_method == "DELETE" and path.startswith("/notes/"):
        note_id = path.split("/notes/")[1]
        if not note_id:
            return response(400, {"error": "note_id is required in path"})
        return delete_note(note_id)

    # Fallback
    return response(404, {"error": "Not found"})


def list_notes():
    # For a small demo, scan is fine
    result = table.scan()
    items = result.get("Items", [])

    # Sort by created_at desc if present
    items.sort(key=lambda x: x.get("created_at", ""), reverse=True)

    return response(200, {"notes": items})


def create_note(content, color=None):
    note_id = uuid.uuid4().hex
    created_at = datetime.utcnow().isoformat() + "Z"

    item = {
        "note_id": note_id,
        "content": content,
        "created_at": created_at,
    }

    if color:
        item["color"] = color

    table.put_item(Item=item)

    return response(201, {"note": item})


def delete_note(note_id):
    # Try delete and return success even if it didn't exist
    table.delete_item(
        Key={"note_id": note_id}
    )

    return response(200, {"deleted": True, "note_id": note_id})
