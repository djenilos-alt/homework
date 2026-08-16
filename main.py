from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs


HOST = "localhost"
PORT = 8000


class MyRequestHandler(BaseHTTPRequestHandler):
    def send_html(self, content, status=200):
        content_bytes = content.encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(content_bytes)))
        self.end_headers()
        self.wfile.write(content_bytes)

    def do_GET(self):
        if self.path == "/":
            self.path = "/contacts"

        if self.path == "/contacts":
            try:
                with open(
                    "templates/contacts.html",
                    "r",
                    encoding="utf-8",
                ) as file:
                    content = file.read()

                self.send_html(content)

            except FileNotFoundError:
                self.send_html(
                    "<h1>500 Internal Server Error</h1>",
                    status=500,
                )

        else:
            content = """
            <!DOCTYPE html>
            <html lang="ru">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport"
                      content="width=device-width, initial-scale=1">
                <title>404</title>
                <link
                    href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
                    rel="stylesheet"
                >
            </head>
            <body>
                <div class="container text-center mt-5">
                    <h1>404</h1>
                    <p>Страница не найдена.</p>
                    <a href="/contacts" class="btn btn-primary">
                        Перейти на страницу контактов
                    </a>
                </div>
            </body>
            </html>
            """

            self.send_html(content, status=404)

    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        post_data = self.rfile.read(content_length)

        data = parse_qs(post_data.decode("utf-8"))

        print("Получены данные POST-запроса:")
        for key, value in data.items():
            print(f"{key}: {value}")

        response = """
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>Данные получены</title>
            <link
                href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
                rel="stylesheet"
            >
        </head>
        <body>
            <div class="container text-center mt-5">
                <h1>Спасибо!</h1>
                <p>Ваши данные успешно отправлены.</p>
                <a href="/contacts" class="btn btn-primary">
                    Вернуться к контактам
                </a>
            </div>
        </body>
        </html>
        """

        self.send_html(response)


def run_server():
    server_address = (HOST, PORT)
    httpd = HTTPServer(server_address, MyRequestHandler)

    print(f"Сервер запущен: http://{HOST}:{PORT}")
    print("Для остановки сервера нажмите Ctrl+C.")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
    finally:
        httpd.server_close()


if __name__ == "__main__":
    run_server()
