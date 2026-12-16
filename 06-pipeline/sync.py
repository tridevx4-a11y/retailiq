"""Publish the local demo feed to an isolated PostgreSQL schema."""

import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
from urllib.request import urlopen
from pathlib import Path
import io
import pandas as pd
import psycopg
from main import clean


class Feed(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/orders.csv":
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/csv")
        self.end_headers()
        self.wfile.write(Path("build/raw.csv").read_bytes())


def sync():
    with HTTPServer(("127.0.0.1", 0), Feed) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            with urlopen(
                f"http://127.0.0.1:{server.server_port}/orders.csv", timeout=10
            ) as feed:
                orders = clean(pd.read_csv(io.BytesIO(feed.read())))
        finally:
            server.shutdown()
            worker.join()
    with psycopg.connect(os.environ["RETAILIQ_DSN"]) as db:
        db.execute("CREATE SCHEMA IF NOT EXISTS retailiq_demo")
        db.execute("""CREATE TABLE IF NOT EXISTS retailiq_demo.orders(
            id bigint primary key, day date, customer bigint, region text, product text,
            units int, discount int, price int, cost int, revenue int, profit int)""")
        db.execute(
            "CREATE TEMP TABLE stage (LIKE retailiq_demo.orders INCLUDING ALL) ON COMMIT DROP"
        )
        with db.cursor().copy("COPY stage FROM STDIN") as stream:
            for row in orders.itertuples(index=False, name=None):
                stream.write_row(row)
        if (
            db.execute("SELECT count(*) FROM stage").fetchone()[0] != len(orders)
            or orders.empty
        ):
            raise ValueError("Incomplete feed")
        db.execute("DELETE FROM retailiq_demo.orders")
        db.execute("INSERT INTO retailiq_demo.orders SELECT * FROM stage")
        print("Published", len(orders), "orders")


if __name__ == "__main__":
    sync()
