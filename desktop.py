
import webview
from pathlib import Path
from main import process_command


class VerityAPI:

    def send_message(self, message):
        try:
            response = process_command(message)
            return response

        except Exception as error:
            return f"Something went wrong: {error}"


api = VerityAPI()

frontend = Path(__file__).parent / "gui" / "index.html"

window = webview.create_window(
    title="Verity",
    url=frontend.resolve().as_uri(),
    x=0,
    y=0,
    width=1100,
    height=600,
    min_size=(800, 550),
    background_color="#171923",
    js_api=api
)

webview.start()
