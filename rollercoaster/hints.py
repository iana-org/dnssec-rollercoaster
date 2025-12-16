import argparse

import dns.rdatatype
import dns.zone
import dns.zonefile


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--origin",
        metavar="domain",
        default=".",
        help="Zone origin",
    )
    parser.add_argument(
        "--input",
        metavar="filename",
        required=True,
        help="Signed zone filename",
        type=argparse.FileType("r"),
    )
    parser.add_argument(
        "--output",
        metavar="filename",
        help="Unsigned zone filename",
        type=argparse.FileType("w"),
    )
    parser.add_argument(
        "--hints",
        metavar="filename",
        help="Name server hints",
        type=argparse.FileType("r"),
    )

    args = parser.parse_args()

    exclude_rdtypes = set(
        [
            dns.rdatatype.DNSKEY,
            dns.rdatatype.RRSIG,
            dns.rdatatype.NSEC,
            dns.rdatatype.NSEC3,
            dns.rdatatype.NSEC3PARAM,
        ]
    )
    exclude_glue = set()

    hints_rrsets = dns.zonefile.read_rrsets(args.hints) if args.hints else None

    zone = dns.zone.from_file(args.input, origin=args.origin, relativize=False)

    with zone.writer() as txn:
        for name, rdataset in txn.iterate_rdatasets():
            if rdataset.rdtype in exclude_rdtypes:
                txn.delete(name, rdataset)
            elif hints_rrsets and name == zone.origin and rdataset.rdtype == dns.rdatatype.NS:
                exclude_glue.update([rr.target for rr in rdataset])
                txn.delete(name, rdataset)
        for name in exclude_glue:
            txn.delete(name, zone.rdclass, dns.rdatatype.A)
            txn.delete(name, zone.rdclass, dns.rdatatype.AAAA)
        for rrset in hints_rrsets or []:
            txn.add(rrset)

    if args.output:
        zone.to_file(args.output)
    else:
        print(zone.to_text(relativize=False))


if __name__ == "__main__":
    main()
