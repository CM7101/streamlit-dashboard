DATA APPS - DOCKER IMAGE MRV1

This folder contains the Streamlit application and Docker configuration.
It is a source project bundle, NOT a pre-built Docker image and NOT proof
that an image has already been pushed.

1. Extract this ZIP on your Ubuntu laptop.
2. Open a terminal inside the extracted data_apps_MRV1 folder.
3. Build the image:
   docker build -t 4techcameroun/data-apps:MRV1 .
4. Test it locally:
   docker run --rm -p 8501:8501 4techcameroun/data-apps:MRV1
5. Open http://localhost:8501 in your browser.
6. Sign in using an account that has permission to push to the
   4techcameroun Docker Hub namespace:
   docker login
7. Push:
   docker push 4techcameroun/data-apps:MRV1

IMPORTANT:
- You cannot push to 4techcameroun unless that account has granted you
  write access, or you have been given authorised credentials/token.
- Never put a Docker Hub password or access token in this folder or share it.
- If you do not have push permission, ask the teacher to add your Docker Hub
  account as a collaborator or provide an approved repository.
- A successful local build is not the same as a successful Docker Hub push.
