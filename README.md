
Utworzenie projektu csvcloudrunjobcloudstorage

https://console.cloud.google.com/artifacts/browse/csvcloudrunjobcloudstorage?project=csvcloudrunjobcloudstorage&cloudshell=true


CI/CD -> Artifact Registry -> stworzenie repo o naziwe demo
Cloud Shell:
git clone https://github.com/s25132/flight-preprocess-gcp
Katalog z Dockerfile:
spahbod@cloudshell:~/flight-preprocess-gcp (csvcloudrunjobcloudstorage)$ gcloud builds submit   --region=europe-central2   --tag europe-central2-docker.pkg.dev/csvcloudrunjobcloudstorage/demo/flight-preprocess:1

Cloud Run Jobs -> wyklikać job