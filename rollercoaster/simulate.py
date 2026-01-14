from dns.dnssectypes import Algorithm

from .keyring import KeyRingHybridSigner
from .render import render_html, render_text

KEYS_FILENAME = "keyring.json"


# logging.basicConfig(level=logging.DEBUG)

keyring = KeyRingHybridSigner(
    # filename=KEYS_FILENAME,
    keyspecs=[
        {"algorithm": Algorithm.RSASHA256, "ksk_size": 2048, "zsk_size": 1536},
        {"algorithm": Algorithm.ECDSAP256SHA256},
    ],
)


print(render_text(keyring))

with open("dashboard.html", "w") as fp:
    fp.write(render_html(keyring))
