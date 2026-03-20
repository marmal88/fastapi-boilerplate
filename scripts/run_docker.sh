#!/bin/bash

docker build -t fastapi .

docker run -p 8000:8000 fastapi
