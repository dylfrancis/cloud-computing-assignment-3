FROM python:3.9-alpine

WORKDIR /home

RUN mkdir -p /home/data/output

COPY IF.txt /home/data/IF.txt
COPY AlwaysRememberUsThisWay.txt /home/data/AlwaysRememberUsThisWay.txt
COPY scripts.py /home/scripts.py

CMD ["python", "/home/scripts.py"]
