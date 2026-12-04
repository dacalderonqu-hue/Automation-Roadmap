# Import necessary libraries
from flask import Flask, request, jsonify  # type: ignore[reportMissingImports]

# Initialize Flask application
app = Flask(__name__)

# Temporary storage for processed events.
# Production systems should use a persistent database.
processed_events = set()

# Define a route to handle incoming webhook requests for leads
@app.route("/webhook/leads", methods=["POST"])
# Define the function to receive and process lead data from the webhook
def receive_lead():
    # Get the JSON payload from the incoming request
    payload = request.get_json(silent=True)
    # Validate that the payload is a dictionary (JSON object)
    if not isinstance(payload, dict):
        return jsonify({"error": "Invalid JSON payload"}), 400

    # Extract event_id and event_type from the payload
    event_id = payload.get("event_id")
    event_type = payload.get("event")

    # Validate that both event_id and event_type are present in the payload
    if not event_id or not event_type:
        return jsonify({
            "error": "Missing event_id or event"
        }), 400

    # Check if the event has already been processed to avoid duplicates
    if event_id in processed_events:
        return jsonify({
            "message": "Event already processed",
            "event_id": event_id
        }), 200

    # Validate that the event type is "lead.created"
    if event_type != "lead.created":
        return jsonify({"error": "Unsupported event"}), 400
    # Extract the lead data from the payload
    lead = payload.get("data")

    # Validate that the lead data is a dictionary
    if not isinstance(lead, dict):
        return jsonify({"error": "Invalid lead data"}), 400

    # Extract name and email from the lead data
    name = lead.get("name")
    email = lead.get("email")

    # Validate that both name and email are present
    if not name or not email:
        return jsonify({
            "error": "Name and email are required"
        }), 400

    #Print the received lead information to the console for debugging purposes
    print(f"New lead received: {name} - {email}")

    # Mark the event as processed only after validation.
    processed_events.add(event_id)

    # Return a success response with the event_id to acknowledge receipt of the lead
    return jsonify({
        "message": "Lead received successfully",
        "event_id": event_id
    }), 200

# Run the Flask application if this script is executed directly
if __name__ == "__main__":
    app.run(
        host="127.0.0.1", # Localhost
        port=5000, # Port number for the Flask application
        debug=True # Enable debug mode for development purposes
    )
