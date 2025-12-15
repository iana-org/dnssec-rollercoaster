FROM python:3.13 AS builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /build

ADD . /build/

# Build application wheel
RUN --mount=type=cache,target=/root/.cache \
    uv build --wheel



FROM ghcr.io/jschlyter/nsd-container

RUN apt-get -y update && apt-get -y upgrade
RUN apt-get -y install bind9-dnsutils
RUN apt-get -y install git pipx
RUN apt-get -y install lighttpd curl

ENV PATH $PATH:/root/.local/bin

COPY --from=builder /build/dist/*.whl /tmp
RUN pipx install /tmp/*.whl
RUN rm -f /tmp/*.whl

ADD entrypoint.sh /
