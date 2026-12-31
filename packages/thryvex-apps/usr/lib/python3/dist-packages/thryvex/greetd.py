"""The greetd login protocol: a 32-bit native-endian length followed by JSON."""
import json
import socket
import struct


class LoginError(Exception):
    pass


class Client:
    def __init__(self, path):
        self.sock = socket.socket(socket.AF_UNIX)
        self.sock.connect(path)

    def _read(self, size):
        data = b""
        while len(data) < size:
            chunk = self.sock.recv(size - len(data))
            if not chunk:
                raise LoginError("The login service stopped responding.")
            data += chunk
        return data

    def request(self, **message):
        body = json.dumps(message).encode()
        self.sock.sendall(struct.pack("=I", len(body)) + body)
        return json.loads(self._read(struct.unpack("=I", self._read(4))[0]))

    def login(self, username, password, command):
        """Authenticate and ask greetd to start the session once this greeter exits."""
        reply = self.request(type="create_session", username=username)
        answered = False
        for _ in range(10):
            if reply["type"] != "auth_message":
                break
            answer = None
            if reply.get("auth_message_type") in ("secret", "visible"):
                if answered:  # a second question (for example a one-time code) is not supported
                    self.request(type="cancel_session")
                    raise LoginError("This account needs a second sign-in step.")
                answer, answered = password, True
            reply = self.request(type="post_auth_message_response", response=answer)
        if reply["type"] == "success":
            reply = self.request(type="start_session", cmd=command, env=[])
            if reply["type"] == "success":
                return
        self.request(type="cancel_session")
        if reply.get("error_type") == "auth_error":
            raise LoginError("Wrong password. Please try again.")
        raise LoginError(reply.get("description") or "Sign in failed.")
