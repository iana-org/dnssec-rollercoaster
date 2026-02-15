# DNSSEC Algorithm Rollover Testbed

## Launch

Several makefile targets are available for starting the rollover tool as well as recursive name servers. To start everything, use `make start`, and to shut down use `make stop`.

While running, a rollover dashboard is available at http://127.0.0.1:8080.


## Default Configuration

The default configuration is to roll a root zone signed with RSA/SHA-256 (2048-bit KSK & 1536-bit ZSK) to ECDSA/P-256/SHA-256. The roll will be performed from RSA to ECDSA and back again indefinite with each 10-day operational window ("slot") compressed to 30 seconds.


## Tested Implementations

The following recursive name servers are currently tested.

- NLNet Labs Unbound
- ISC BIND

Adding support for additional implementations should be relative straightforward.
