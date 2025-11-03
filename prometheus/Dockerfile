FROM prom/prometheus:latest

COPY ./prometheus.yml /etc/prometheus/prometheus.yml

ENTRYPOINT ["prometheus"]
CMD ["--config.file=/etc/prometheus/prometheus.yml", "--storage.tsdb.path=/prometheus"]
