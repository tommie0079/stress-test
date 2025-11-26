## 1. Install docker Ubuntu
[Setup](https://docs.docker.com/engine/install/ubuntu/)

## 2. Git 

### git install
```
sudo apt install git-all
```

### docker compose 

```
docker-compose up -d --scale worker=4
```
If your server has 4 CPU cores, run:

### docker status 
```
docker ps
```


## Troubleshooting
```
docker logs <Container name>
```

## Access the Interface: ##
Open your browser and go to http://localhost:8089
