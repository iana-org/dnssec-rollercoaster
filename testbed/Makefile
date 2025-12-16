COMPOSE=	docker compose
VOLUMES=	testbed_rollercoaster


up: root.zone
	$(COMPOSE) up -d rollercoaster
	sleep 20
	$(MAKE) up-unbound
	$(MAKE) up-bind

up-unbound: root.anchors
	$(COMPOSE) create unbound
	$(COMPOSE) cp root.anchors unbound:/etc/unbound/root.anchors
	$(COMPOSE) start unbound

up-bind: named.conf.local rndc.conf
	$(COMPOSE) create bind
	$(COMPOSE) cp named.conf.local bind:/etc/bind/named.conf.local
	$(COMPOSE) start bind
	$(COMPOSE) exec bind rndc-confgen -a
	$(COMPOSE) exec bind /bin/sh -c "chmod 444 /etc/bind/rndc.key"
	$(COMPOSE) restart bind

down:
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

named.conf.local: root.anchors
	python3 trust_anchors.py < $< > $@

root.anchors:
	curl -f -o $@ http://127.0.0.1:8080/root.anchors

root.zone:
	curl -f -o $@ https://www.internic.net/domain/root.zone

clean:
	rm -f root.zone root.anchors
	rm -f named.conf.local
	-docker compose down
	-docker volume rm $(VOLUMES)
