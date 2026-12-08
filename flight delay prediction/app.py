import os

from flight_delay_prediction.web import create_app

app = create_app()


if __name__ == "__main__":
    try:
        app.run(
            host="127.0.0.1",
            port=int(os.getenv("PORT", "5000")),
            debug=False,
        )
    except KeyboardInterrupt:
        print("\nStopped flight delay dashboard.")