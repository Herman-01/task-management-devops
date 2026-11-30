# Task Management System — DevOps Project

Flask + MySQL task manager, packaged with Docker Compose and a starter Jenkins pipeline.

## Start on Windows (Docker Desktop)

1. Open this folder in VS Code and start Docker Desktop.
2. In VS Code PowerShell, run:

   ```powershell
   Copy-Item .env.example .env
   notepad .env
   ```

3. **Change both example passwords** in `.env` to strong, different passwords. Save the file.
4. Run:

   ```powershell
   docker compose up --build -d --wait
   ```

5. Open http://localhost:5000. Test Add, Complete, and Delete.
6. Check containers: `docker compose ps`.
7. Stop: `docker compose down` (preserves tasks). **Do not use `down -v`**, which deletes the database volume.

## Files

- `app.py`: Flask routes and MySQL queries.
- `templates/index.html`: dashboard.
- `static/style.css`: styling.
- `Dockerfile`: Python app image.
- `docker-compose.yml`: app, MySQL, and persistent storage.
- `Jenkinsfile`: initial GitHub checkout, Docker build, deploy, and health check pipeline.
- `.env.example`: example settings; `.env` must remain private.

## Jenkins / EC2 (later steps)

The Jenkinsfile is a **starter** pipeline, not an automatically working cloud deployment. On the EC2 machine hosting the app, install Docker and the Compose plugin; configure Jenkins with a GitHub Pipeline-from-SCM job, access to Docker, and a private `.env` file in the deployment workspace. The Jenkins agent must have Docker permissions and curl. Prefer a dedicated deployment agent; do not expose Jenkins publicly without authentication and restricted network access. GitHub webhooks or polling must be configured separately to trigger automatic builds. Jenkins should deploy to the same host (or use a secure remote deployment mechanism).

## S3 backup and CloudWatch (later steps)

AWS IAM user and managed/custom policies, an EC2 IAM role, S3 MySQL backups, and a CloudWatch CPU alarm will be configured in the AWS steps. They are **not yet provisioned by these files**. Do not commit AWS credentials or database backups to GitHub. Use an EC2 instance role with scoped S3 access for backups.

## Important

This is a classroom demonstration, not a production multi-user service: it has no user accounts or authentication. Keep access restricted to your own testing environment.
