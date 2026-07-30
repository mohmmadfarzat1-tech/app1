# app1

This is implementation of the RAG model for question answering.

## Requirements

- python 3.8 or later

#### Install python using Miniconda

1) Dowload and install Miniconda from [here] (https://docs.anaconda.com/free/miniconda/#quick-command-line-install)
2) create a new enviroment using the following command:
```bash
$ conda create -n my_app11 python =3
```

3) activate the inviroment :
```bash
$ conda activate my_app11
```
### setup the enviroment variables

```bash
$ copy .env.example .env
```

## Run the FastAPI server
```bash
$ uvicoren main:app --reload 
```
