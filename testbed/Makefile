COMPOSE=	docker compose
VOLUMES=	testbed_rollercoaster


start:
	$(MAKE) start-rollercoaster
	sleep 20
	$(MAKE) start-unbound
	$(MAKE) start-bind

start-rollercoaster: root.zone
	$(COMPOSE) up -d rollercoaster

start-unbound: root.anchors
	$(COMPOSE) create unbound
	$(COMPOSE) cp root.anchors unbound:/etc/unbound/root.anchors
	$(COMPOSE) start unbound

start-bind: named.conf.ta
	$(COMPOSE) create bind
	$(COMPOSE) cp named.conf.ta bind:/etc/bind/named.conf.ta
	$(COMPOSE) start bind
	$(COMPOSE) exec bind rndc-confgen -a
	$(COMPOSE) exec bind /bin/sh -c "chmod 444 /etc/bind/rndc.key"
	$(COMPOSE) restart bind

stop-unbound:
	$(COMPOSE) down unbound

stop-bind:
	$(COMPOSE) down bind

stop:
	$(COMPOSE) down

ta-unbound:
	$(COMPOSE) exec unbound cat /etc/unbound/root.anchors

ta-bind:
	$(COMPOSE) exec bind rndc secroots
	$(COMPOSE) exec bind cat /var/cache/bind/named.secroots

cli:
	$(COMPOSE) exec rollercoaster bash

axfr:
	$(COMPOSE) exec rollercoaster dig @127.0.0.1 . axfr

named.conf.ta: root.anchors
	python3 trust_anchors.py < $< > $@

root.anchors:
	curl -f -o $@ http://127.0.0.1:8080/root.anchors

root.zone:
	curl -f -o $@ https://www.internic.net/domain/root.zone

clean:
	rm -f root.anchors named.conf.ta

realclean: clean
	rm -f root.zone
	-docker compose down
	-docker volume rm $(VOLUMES)
