import unittest
import threading
from urllib.request import urlopen
from urllib.error import HTTPError
from http.server import HTTPServer
from server import Handler

class TestSimulator(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = "http://127.0.0.1:%s/recepcion_datos_4.cgi" % self.server.server_port
    def tearDown(self):
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()
    def test_status(self):
        with urlopen(self.url, b"idOperacion=1002", timeout=2) as r:
            self.assertIn(b"on_off=0", r.read())
    def test_alarm(self):
        with urlopen(self.url, b"idOperacion=1079", timeout=2) as r:
            self.assertIn(b"alarma_simulada=0", r.read())
    def test_write_rejected(self):
        with self.assertRaises(HTTPError) as e:
            urlopen(self.url, b"idOperacion=1013&on_off=1", timeout=2)
        self.assertEqual(e.exception.code, 501)

if __name__ == "__main__":
    unittest.main()
