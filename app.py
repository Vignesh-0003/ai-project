import webview
import threading
import os
import signal
import main


class API:
    def start_camera(self):
        t = threading.Thread(target=main.main, daemon=True)
        t.start()

    def stop_camera(self):
        main.stop_camera()

    def exit_app(self):
        main.stop_camera()
        # Wait briefly for camera to release, then force-kill the entire process
        def _kill():
            import time
            time.sleep(0.5)
            os.kill(os.getpid(), signal.SIGTERM)
        threading.Thread(target=_kill, daemon=True).start()


if __name__ == '__main__':
    api = API()

    window = webview.create_window(
        "AI Virtual Mouse",
        "index.html",
        js_api=api,
        width=500,
        height=650,
        resizable=True
    )

    webview.start()