import json
import os
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlsplit


VOTER_ID_PATTERN = re.compile(r"[A-Za-z0-9_-]{1,32}\Z")
MAX_REQUEST_BODY = 1024 * 1024


class ApiError(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status
        self.message = message


class PollService:
    def __init__(self):
        self._lock = threading.Lock()
        self._polls = {}
        self._sequence = 0

    @staticmethod
    def _normalize_title(value):
        if not isinstance(value, str):
            raise ApiError(400, "title must be a string")

        title = value.strip()
        if not 1 <= len(title) <= 80:
            raise ApiError(400, "title length must be between 1 and 80")
        return title

    @staticmethod
    def _normalize_options(value):
        if not isinstance(value, list):
            raise ApiError(400, "options must be an array")
        if not 2 <= len(value) <= 8:
            raise ApiError(400, "options must contain between 2 and 8 items")

        normalized = []
        seen = set()
        for item in value:
            if not isinstance(item, str):
                raise ApiError(400, "each option must be a string")

            option = item.strip()
            if not 1 <= len(option) <= 40:
                raise ApiError(
                    400, "each option length must be between 1 and 40"
                )
            if option in seen:
                raise ApiError(400, "options must be unique")

            seen.add(option)
            normalized.append(option)

        return normalized

    @staticmethod
    def _snapshot(poll_id, poll):
        option_order = poll["options"]
        vote_counts = {option: 0 for option in option_order}

        for selected_option in poll["voters"].values():
            vote_counts[selected_option] += 1

        indexed_options = list(enumerate(option_order))
        indexed_options.sort(
            key=lambda item: (-vote_counts[item[1]], item[0])
        )

        return {
            "id": poll_id,
            "title": poll["title"],
            "status": poll["status"],
            "results": [
                {"option": option, "votes": vote_counts[option]}
                for _index, option in indexed_options
            ],
            "total_votes": len(poll["voters"]),
        }

    def create_poll(self, body):
        title = self._normalize_title(body.get("title"))
        options = self._normalize_options(body.get("options"))

        with self._lock:
            self._sequence += 1
            poll_id = f"poll_{self._sequence}"
            poll = {
                "title": title,
                "status": "open",
                "options": tuple(options),
                "voters": {},
            }
            self._polls[poll_id] = poll
            return self._snapshot(poll_id, poll)

    def vote(self, poll_id, voter_id, body):
        if not VOTER_ID_PATTERN.fullmatch(voter_id):
            raise ApiError(
                400,
                "voter_id must contain 1 to 32 letters, digits, underscores or hyphens",
            )

        option = body.get("option")
        if not isinstance(option, str):
            raise ApiError(400, "option must be a string")

        with self._lock:
            poll = self._polls.get(poll_id)
            if poll is None:
                raise ApiError(404, "poll not found")
            if poll["status"] != "open":
                raise ApiError(409, "poll is closed")
            if option not in poll["options"]:
                raise ApiError(400, "option does not exist in this poll")

            poll["voters"][voter_id] = option
            return self._snapshot(poll_id, poll)

    def close_poll(self, poll_id):
        with self._lock:
            poll = self._polls.get(poll_id)
            if poll is None:
                raise ApiError(404, "poll not found")

            poll["status"] = "closed"
            return self._snapshot(poll_id, poll)

    def reset(self):
        with self._lock:
            self._polls.clear()
            self._sequence = 0


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, _format, *_args):
        return

    def send_json(self, status, value):
        data = json.dumps(
            value, ensure_ascii=False, allow_nan=False
        ).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def read_json(self):
        raw_length = self.headers.get("Content-Length", "0").strip()
        try:
            length = int(raw_length)
        except ValueError as exc:
            raise ApiError(400, "invalid Content-Length") from exc

        if length < 0 or length > MAX_REQUEST_BODY:
            raise ApiError(400, "invalid request body size")

        raw_body = self.rfile.read(length)
        if not raw_body:
            return {}

        try:
            value = json.loads(raw_body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ApiError(400, "request body must be valid JSON") from exc

        if not isinstance(value, dict):
            raise ApiError(400, "request body must be a JSON object")
        return value

    def parts(self):
        path = urlsplit(self.path).path
        if not path.startswith("/"):
            raise ApiError(404, "not found")
        return [unquote(item) for item in path[1:].split("/")]

    def send_api_error(self, exc):
        self.send_json(exc.status, {"error": exc.message})

    def do_GET(self):
        try:
            if self.parts() == ["health"]:
                self.send_json(200, {"status": "ok"})
                return

            route = self.parts()
            if (
                len(route) == 3
                and route[0] == "polls"
                and route[2] == "close"
            ) or (
                len(route) == 4
                and route[0] == "polls"
                and route[2] == "votes"
            ):
                raise ApiError(405, "method not allowed")

            raise ApiError(404, "not found")
        except ApiError as exc:
            self.send_api_error(exc)
        except (BrokenPipeError, ConnectionResetError):
            return
        except Exception:
            self.send_json(500, {"error": "internal server error"})

    def do_POST(self):
        try:
            body = self.read_json()
            route = self.parts()

            if route == ["reset"]:
                self.server.service.reset()
                self.send_json(200, {"ok": True})
                return

            if route == ["polls"]:
                result = self.server.service.create_poll(body)
                self.send_json(200, result)
                return

            if (
                len(route) == 3
                and route[0] == "polls"
                and route[2] == "close"
            ):
                result = self.server.service.close_poll(route[1])
                self.send_json(200, result)
                return

            if (
                len(route) == 4
                and route[0] == "polls"
                and route[2] == "votes"
            ):
                raise ApiError(405, "method not allowed")

            raise ApiError(404, "not found")
        except ApiError as exc:
            self.send_api_error(exc)
        except (BrokenPipeError, ConnectionResetError):
            return
        except Exception:
            self.send_json(500, {"error": "internal server error"})

    def do_PUT(self):
        try:
            body = self.read_json()
            route = self.parts()

            if (
                len(route) == 4
                and route[0] == "polls"
                and route[2] == "votes"
            ):
                result = self.server.service.vote(
                    route[1], route[3], body
                )
                self.send_json(200, result)
                return

            if route == ["polls"]:
                raise ApiError(405, "method not allowed")

            raise ApiError(404, "not found")
        except ApiError as exc:
            self.send_api_error(exc)
        except (BrokenPipeError, ConnectionResetError):
            return
        except Exception:
            self.send_json(500, {"error": "internal server error"})

    def do_DELETE(self):
        self.send_json(405, {"error": "method not allowed"})

    def do_PATCH(self):
        self.send_json(405, {"error": "method not allowed"})


class PollHTTPServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, server_address, handler_class, service):
        self.service = service
        super().__init__(server_address, handler_class)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    server = PollHTTPServer(("0.0.0.0", port), Handler, PollService())
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
