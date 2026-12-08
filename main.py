import requests
import flask
import yaml
import jinja2
import click

def main():
    print("SCA security analysis demo")
    print("Requests:", requests.__version__)
    print("Flask:", flask.__version__)

if __name__ == "__main__":
    main()