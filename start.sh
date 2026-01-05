#!/usr/bin/env bash

cd src
gunicorn --config ../gunicorn_config.py main:app
