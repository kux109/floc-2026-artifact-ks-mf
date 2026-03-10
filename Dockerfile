FROM ubuntu:22.04

RUN apt-get update && apt-get install -y \
    build-essential \
    zlib1g-dev \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

RUN pip3 install matplotlib

WORKDIR /app

COPY . /app/

WORKDIR /app/minisat/core
ENV MROOT=/app/minisat
RUN make

WORKDIR /app

CMD ["/bin/bash"]
