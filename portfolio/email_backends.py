"""Console email backend na malinis i-copy ang reset link sa local dev.

Prints the plain email body (walang quoted-printable line wrapping).
"""
from django.core.mail.backends.console import EmailBackend as DjangoConsoleBackend


class ReadableConsoleEmailBackend(DjangoConsoleBackend):
    def write_message(self, message):
        self.stream.write(
            f"To: {', '.join(message.to)}\n"
            f"Subject: {message.subject}\n\n"
            f"{message.body}\n"
            f"{'-' * 72}\n"
        )
        self.stream.flush()
