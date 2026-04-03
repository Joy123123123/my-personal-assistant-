import logging
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request

from agent import execute_command, interpret_command

app = Flask(__name__)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

# In-memory log store (most recent entries first, capped at 200)
_MAX_LOGS = 200
execution_logs: list[dict] = []


def _record_log(entry: dict) -> None:
    execution_logs.insert(0, entry)
    if len(execution_logs) > _MAX_LOGS:
        execution_logs.pop()


@app.route("/execute", methods=["POST"])
def execute():
    """Receive a natural language command and execute it on the server.

    Expected JSON body:
        { "command": "<natural language instruction>" }

    Returns JSON:
        {
            "command": "<bash command>",
            "stdout": "...",
            "stderr": "...",
            "returncode": 0
        }
    """
    data = request.get_json(silent=True) or {}
    user_input = data.get("command", "").strip()

    if not user_input:
        return jsonify({"error": "Missing 'command' field in request body."}), 400

    logger.info("Received instruction: %s", user_input)

    try:
        bash_command = interpret_command(user_input)
        result = execute_command(bash_command)
    except Exception:
        logger.exception("Error processing command")
        return jsonify({"error": "An internal error occurred while processing the command."}), 500

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "instruction": user_input,
        **result,
    }
    _record_log(entry)
    logger.info("Executed: %s (rc=%s)", result["command"], result["returncode"])

    return jsonify(result)


@app.route("/logs", methods=["GET"])
def logs():
    """Return recent execution logs as JSON."""
    return jsonify(execution_logs)


@app.route("/", methods=["GET"])
def index():
    """Serve the dashboard."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
