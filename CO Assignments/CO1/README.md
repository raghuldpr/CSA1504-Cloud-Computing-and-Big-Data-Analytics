# CSA15 – Cloud Computing and Big Data Analytics — CO1 Assignment

**Assignment Title:** Design, Analyse and Validate a Cloud-Based Solution for Migrating a Legacy University Management System  
**Student Name:** D Raghul  
**Register Number:** 192511115  
**Department:** CSE  
**Academic Year:** Year 2  
**Faculty Name:** Chenni Kumaran J  
**Institution:** Saveetha Institute of Medical and Technical Sciences  
**Submission Date:** 28 December 2026  
**GitHub Repository:** https://github.com/raghuldpr/CSA1504-Cloud-Computing-and-Big-Data-Analytics  

## Folder Structure
```text
Subjects/Cloud-Computing/CO1/
├── Cloud_CO1_Assignment.pdf          # Completed PDF (43 pages; monochrome prose + colour code & diagrams)
├── README.md                         # This documentation
├── build_pdfs.py                     # Single-PDF builder script
├── generate_diagrams.py              # Colour diagrams, charts & terminal snapshot generator
├── Source_Original/                  # Verbatim college assignment slices
├── diagrams/colour/                  # 5 readable colour diagrams & charts
├── Source_Code/
│   ├── app.py                        # Flask + SQLite REST API (Result, Fee, Library, Health)
│   ├── Dockerfile                    # python:3.12-slim + gunicorn container image
│   ├── requirements.txt              # Flask==3.1.0, gunicorn==23.0.0
│   └── calc_verify.py                # Verified math for Tasks 4, 10, and 11
└── Outputs/
    ├── calculations_verified.txt     # Verbatim calc_verify.py output
    ├── docker_build.log              # Real Docker build log (smart-campus-api:co1)
    └── task9_docker_test_evidence.txt# Real docker ps/stats/logs & curl HTTP 200/404 outputs
```

## Task 9 Proof-of-Concept — Build, Run & Test
Executed on **Ubuntu 24.04.5 LTS** with **Docker 29.10.0** and **`curl 8.5.0`**:
```bash
docker build -t smart-campus-api:co1 Source_Code
docker run -d --name smart-campus-poc -p 5000:5000 smart-campus-api:co1

curl -sS -i http://127.0.0.1:5000/health
curl -sS -i http://127.0.0.1:5000/api/v1/results/192511115          # HTTP 200 OK
curl -sS -i http://127.0.0.1:5000/api/v1/fees/192511115             # HTTP 200 OK
curl -sS -i "http://127.0.0.1:5000/api/v1/library/search?q=cloud"   # HTTP 200 OK
curl -sS -i http://127.0.0.1:5000/api/v1/results/999999999          # HTTP 404 NOT FOUND

docker logs smart-campus-poc
docker rm -f smart-campus-poc
```

### Verified Execution Summary
- **Image built:** `smart-campus-api:co1` (ID `025aa7f87a37`, `200MB`)
- **Container memory:** `45.84MiB` (`0.02%` CPU idle)
- **Functional tests:** `/health`, `/api/v1/results/192511115`, `/api/v1/fees/192511115`, and `/api/v1/library/search?q=cloud` all returned **`HTTP/1.1 200 OK`** with valid JSON.
- **Failure case:** `/api/v1/results/999999999` returned **`HTTP/1.1 404 NOT FOUND`** with `STUDENT_NOT_FOUND`.
- **PaaS deployment note:** No external public-cloud account credentials are connected in this environment; exact Docker-based PaaS deployment steps (e.g., Render / Cloud Run) are documented inside `Cloud_CO1_Assignment.pdf` (Task 9).
